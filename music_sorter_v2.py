#!/usr/bin/env python3
"""
Music Library Auto-Sorter v2.0
Automatically sorts music files using metadata (ID3 tags) and filename analysis
Dynamic configuration - works with any music library structure

Author: Music Auto-Sorter Contributors
License: MIT
"""

import os
import shutil
import json
import hashlib
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, Tuple, Optional, List
import re

# Try to import mutagen for metadata reading
try:
    from mutagen import File as MutagenFile
    MUTAGEN_AVAILABLE = True
except ImportError:
    MUTAGEN_AVAILABLE = False


class ConfigurationError(Exception):
    """Raised when configuration is invalid"""
    pass


class MusicSorter:
    """Main music sorting engine with dynamic configuration"""

    def __init__(self, config_path: str = None, genre_mapping_path: str = None):
        """
        Initialize MusicSorter with dynamic configuration

        Args:
            config_path: Path to config.json file
            genre_mapping_path: Path to genre_mapping.json file
        """
        # Determine script directory
        self.script_dir = Path(__file__).parent.absolute()

        # Load configuration files
        self.config_path = Path(config_path) if config_path else self.script_dir / "config.json"
        self.genre_mapping_path = Path(genre_mapping_path) if genre_mapping_path else self.script_dir / "config" / "genre_mapping.json"

        # Load configurations
        self.config = self.load_config()
        self.genre_mapping = self.load_genre_mapping()

        # Set up paths from config
        self.base_music_dir = Path(self.config['paths']['music_library']).expanduser()
        self.unsorted_dir = Path(self.config['paths']['unsorted_folder']).expanduser()
        self.log_dir = Path(self.config['paths'].get('log_directory', './logs')).expanduser()

        # Create log directory if needed
        self.log_dir.mkdir(parents=True, exist_ok=True)

        # Statistics
        self.stats = {
            'processed': 0,
            'moved': 0,
            'duplicates': 0,
            'junk_deleted': 0,
            'errors': 0,
            'by_category': {}
        }

        # Log file
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        self.log_file = self.log_dir / f"sort_{timestamp}.log"

        # Validate configuration
        self.validate_configuration()

    def load_config(self) -> Dict:
        """Load main configuration file"""
        if not self.config_path.exists():
            raise ConfigurationError(
                f"Configuration file not found: {self.config_path}\n"
                f"Please create config.json from config.template.json"
            )

        try:
            with open(self.config_path, 'r') as f:
                config = json.load(f)

            # Validate required keys
            required_keys = ['paths', 'categories', 'sorting', 'file_handling', 'logging']
            for key in required_keys:
                if key not in config:
                    raise ConfigurationError(f"Missing required configuration key: {key}")

            return config
        except json.JSONDecodeError as e:
            raise ConfigurationError(f"Invalid JSON in config file: {e}")

    def load_genre_mapping(self) -> Dict:
        """Load genre mapping configuration"""
        if not self.genre_mapping_path.exists():
            self.log(f"Genre mapping file not found: {self.genre_mapping_path}", "WARNING")
            self.log("Using minimal default configuration", "WARNING")
            return self.get_default_genre_mapping()

        try:
            with open(self.genre_mapping_path, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            raise ConfigurationError(f"Invalid JSON in genre mapping file: {e}")

    def get_default_genre_mapping(self) -> Dict:
        """Return minimal default genre mapping"""
        return {
            "categories": {
                "Compilations": {
                    "genres": ["various", "unknown"],
                    "artists": [],
                    "keywords": []
                }
            },
            "junk_files": ["desktop.ini", "thumbs.db", ".jpg", ".png"],
            "supported_formats": [".mp3", ".m4a", ".flac", ".wav", ".ogg", ".aac"]
        }

    def validate_configuration(self):
        """Validate configuration and paths"""
        # Check if base music directory exists
        if not self.base_music_dir.exists():
            raise ConfigurationError(
                f"Music library directory does not exist: {self.base_music_dir}\n"
                f"Please update the 'music_library' path in config.json"
            )

        # Create unsorted directory if it doesn't exist
        if not self.unsorted_dir.exists():
            self.unsorted_dir.mkdir(parents=True, exist_ok=True)
            self.log(f"Created unsorted directory: {self.unsorted_dir}", "INFO")

        # Create category directories if enabled
        if self.config['categories'].get('_enabled', True):
            for category in self.config['categories']['folders']:
                category_path = self.base_music_dir / category
                if not category_path.exists():
                    category_path.mkdir(parents=True, exist_ok=True)
                    self.log(f"Created category directory: {category}", "INFO")

    def log(self, message: str, level: str = "INFO"):
        """Write to log file and optionally console"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_message = f"[{timestamp}] [{level}] {message}"

        # Console output if enabled
        if self.config['logging'].get('console_output', True):
            print(log_message)

        # File logging if enabled
        if self.config['logging'].get('enabled', True):
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(log_message + '\n')

    def is_junk_file(self, filename: str) -> bool:
        """Check if file is junk/system file"""
        filename_lower = filename.lower()
        junk_patterns = self.genre_mapping.get('junk_files', [])

        for pattern in junk_patterns:
            if pattern.startswith('.'):
                # File extension pattern
                if filename_lower.endswith(pattern):
                    return True
            else:
                # Filename pattern
                if pattern.lower() in filename_lower:
                    return True
        return False

    def get_file_hash(self, filepath: Path) -> str:
        """Calculate MD5 hash of file for duplicate detection"""
        hash_md5 = hashlib.md5()
        try:
            with open(filepath, "rb") as f:
                for chunk in iter(lambda: f.read(8192), b""):
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except Exception as e:
            self.log(f"Error hashing file {filepath}: {e}", "ERROR")
            return ""

    def read_metadata(self, filepath: Path) -> Tuple[Optional[str], Optional[str], Optional[str]]:
        """Read genre, artist, and title from file metadata"""
        if not MUTAGEN_AVAILABLE or not self.config['sorting'].get('use_metadata', True):
            return None, None, None

        try:
            audio = MutagenFile(filepath, easy=True)
            if audio is None:
                return None, None, None

            genre = audio.get('genre', [None])[0] if 'genre' in audio else None
            artist = audio.get('artist', [None])[0] if 'artist' in audio else None
            title = audio.get('title', [None])[0] if 'title' in audio else None

            return genre, artist, title
        except Exception as e:
            self.log(f"Error reading metadata from {filepath.name}: {e}", "WARNING")
            return None, None, None

    def categorize_by_metadata(self, genre: str, artist: str) -> Optional[str]:
        """Categorize based on metadata"""
        if not genre and not artist:
            return None

        genre_lower = (genre or "").lower()
        artist_lower = (artist or "").lower()
        case_sensitive = self.config['sorting'].get('case_sensitive', False)

        for category, rules in self.genre_mapping['categories'].items():
            # Check genre match
            genres = rules.get('genres', [])
            for g in genres:
                check_genre = g if case_sensitive else g.lower()
                search_genre = genre if case_sensitive else genre_lower
                if check_genre in search_genre:
                    return category

            # Check artist match
            artists = rules.get('artists', [])
            for a in artists:
                check_artist = a if case_sensitive else a.lower()
                search_artist = artist if case_sensitive else artist_lower
                if check_artist in search_artist:
                    return category

        return None

    def categorize_by_filename(self, filename: str) -> Optional[str]:
        """Categorize based on filename patterns"""
        filename_search = filename if self.config['sorting'].get('case_sensitive', False) else filename.lower()

        for category, rules in self.genre_mapping['categories'].items():
            # Check keywords in filename
            keywords = rules.get('keywords', [])
            for keyword in keywords:
                check_keyword = keyword if self.config['sorting'].get('case_sensitive', False) else keyword.lower()
                if check_keyword in filename_search:
                    return category

            # Check artist names in filename
            artists = rules.get('artists', [])
            for artist in artists:
                check_artist = artist if self.config['sorting'].get('case_sensitive', False) else artist.lower()
                if check_artist in filename_search:
                    return category

        return None

    def get_destination_path(self, category: str, filename: str, artist: str = None, album: str = None) -> Path:
        """Get destination path for categorized file"""
        dest_path = self.base_music_dir / category

        # Create artist folder if enabled
        if self.config['sorting'].get('create_artist_folders', False) and artist:
            # Clean artist name for folder
            clean_artist = "".join(c for c in artist if c.isalnum() or c in (' ', '-', '_')).strip()
            dest_path = dest_path / clean_artist

        # Create album folder if enabled
        if self.config['sorting'].get('create_album_folders', False) and album:
            # Clean album name for folder
            clean_album = "".join(c for c in album if c.isalnum() or c in (' ', '-', '_')).strip()
            dest_path = dest_path / clean_album

        # Create directory if it doesn't exist
        dest_path.mkdir(parents=True, exist_ok=True)

        return dest_path / filename

    def file_exists_in_destination(self, dest_path: Path, source_path: Path) -> bool:
        """Check if file already exists (by hash comparison)"""
        if not dest_path.exists():
            return False

        # Quick size check first
        if dest_path.stat().st_size != source_path.stat().st_size:
            return False

        # Compare hashes for exact duplicate detection
        source_hash = self.get_file_hash(source_path)
        dest_hash = self.get_file_hash(dest_path)

        return source_hash == dest_hash and source_hash != ""

    def move_file(self, source: Path, category: str, artist: str = None, album: str = None) -> bool:
        """Move file to categorized destination"""
        try:
            dest_path = self.get_destination_path(category, source.name, artist, album)

            # Check for duplicates
            if self.file_exists_in_destination(dest_path, source):
                self.log(f"Duplicate found: {source.name} already exists in {category}", "INFO")
                self.stats['duplicates'] += 1

                # Delete duplicate if configured
                if self.config['file_handling'].get('delete_duplicates', True):
                    source.unlink()
                    self.log(f"Deleted duplicate: {source.name}", "INFO")
                return True

            # Handle filename conflicts
            conflict_handling = self.config['file_handling'].get('handle_conflicts', 'rename')
            if dest_path.exists():
                if conflict_handling == 'rename':
                    # Append number to filename
                    stem = dest_path.stem
                    suffix = dest_path.suffix
                    counter = 1
                    while dest_path.exists():
                        dest_path = dest_path.parent / f"{stem}_{counter}{suffix}"
                        counter += 1
                    self.log(f"Filename conflict resolved: renamed to {dest_path.name}", "INFO")
                elif conflict_handling == 'skip':
                    self.log(f"Skipping {source.name}: file exists at destination", "WARNING")
                    return False
                elif conflict_handling == 'overwrite':
                    self.log(f"Overwriting existing file: {dest_path.name}", "WARNING")

            # Move or copy file
            if self.config['file_handling'].get('move_files', True):
                shutil.move(str(source), str(dest_path))
                action = "Moved"
            else:
                shutil.copy2(str(source), str(dest_path))
                action = "Copied"

            self.log(f"{action}: {source.name} -> {category}/{dest_path.name}", "SUCCESS")
            self.stats['moved'] += 1

            # Track by category
            if category not in self.stats['by_category']:
                self.stats['by_category'][category] = 0
            self.stats['by_category'][category] += 1

            return True

        except Exception as e:
            self.log(f"Error moving {source.name}: {e}", "ERROR")
            self.stats['errors'] += 1
            return False

    def process_file(self, filepath: Path):
        """Process a single music file"""
        self.stats['processed'] += 1

        # Check if junk file
        if self.is_junk_file(filepath.name):
            junk_handling = self.config['file_handling'].get('handle_junk_files', 'delete')
            if junk_handling == 'delete':
                try:
                    filepath.unlink()
                    self.log(f"Deleted junk file: {filepath.name}", "INFO")
                    self.stats['junk_deleted'] += 1
                except Exception as e:
                    self.log(f"Error deleting junk file {filepath.name}: {e}", "ERROR")
            return

        # Check if supported audio format
        supported_formats = self.genre_mapping.get('supported_formats', ['.mp3', '.m4a', '.flac'])
        if filepath.suffix.lower() not in supported_formats:
            self.log(f"Skipping unsupported format: {filepath.name}", "WARNING")
            return

        # Try metadata-based categorization first
        category = None
        artist = None
        album = None

        if self.config['sorting'].get('use_metadata', True):
            genre, artist, title = self.read_metadata(filepath)
            if genre or artist:
                category = self.categorize_by_metadata(genre, artist)
                if category:
                    self.log(f"Categorized by metadata: {filepath.name} -> {category} (Genre: {genre}, Artist: {artist})", "INFO")

        # Fall back to filename analysis
        if not category and self.config['sorting'].get('use_filename_analysis', True):
            category = self.categorize_by_filename(filepath.name)
            if category:
                self.log(f"Categorized by filename: {filepath.name} -> {category}", "INFO")

        # Use default category if still no match
        if not category:
            category = self.config['sorting'].get('default_category', 'Compilations')
            self.log(f"Could not categorize: {filepath.name} -> {category} (default)", "INFO")

        # Move file to destination
        self.move_file(filepath, category, artist, album)

    def sort_music(self):
        """Main sorting function"""
        self.log("=" * 80, "INFO")
        self.log("Music Sorting Started", "INFO")
        self.log("=" * 80, "INFO")
        self.log(f"Version: 2.0 (Dynamic Configuration)", "INFO")
        self.log(f"Source: {self.unsorted_dir}", "INFO")
        self.log(f"Destination: {self.base_music_dir}", "INFO")
        self.log(f"Config: {self.config_path}", "INFO")
        self.log(f"Genre Mapping: {self.genre_mapping_path}", "INFO")
        self.log(f"Metadata reading: {'Enabled' if MUTAGEN_AVAILABLE and self.config['sorting']['use_metadata'] else 'Disabled'}", "INFO")
        self.log("=" * 80, "INFO")

        # Check if unsorted directory exists
        if not self.unsorted_dir.exists():
            self.log(f"Unsorted directory does not exist: {self.unsorted_dir}", "ERROR")
            return

        # Get all files in unsorted directory (including subdirectories)
        all_files = []
        for root, dirs, files in os.walk(self.unsorted_dir):
            for file in files:
                all_files.append(Path(root) / file)

        total_files = len(all_files)
        if total_files == 0:
            self.log("No files found in Unsorted folder", "INFO")
            return

        self.log(f"Found {total_files} files to process", "INFO")
        self.log("=" * 80, "INFO")

        # Process each file
        for idx, filepath in enumerate(all_files, 1):
            self.log(f"[{idx}/{total_files}] Processing: {filepath.name}", "INFO")
            self.process_file(filepath)

        # Print summary
        self.print_summary()

    def print_summary(self):
        """Print sorting summary"""
        self.log("=" * 80, "INFO")
        self.log("Sorting Complete - Summary", "INFO")
        self.log("=" * 80, "INFO")
        self.log(f"Files processed: {self.stats['processed']}", "INFO")
        self.log(f"Files moved: {self.stats['moved']}", "INFO")
        self.log(f"Duplicates found: {self.stats['duplicates']}", "INFO")
        self.log(f"Junk files deleted: {self.stats['junk_deleted']}", "INFO")
        self.log(f"Errors: {self.stats['errors']}", "INFO")

        if self.stats['by_category']:
            self.log("", "INFO")
            self.log("Files by Category:", "INFO")
            for category, count in sorted(self.stats['by_category'].items()):
                self.log(f"  {category}: {count} files", "INFO")

        self.log("=" * 80, "INFO")
        self.log(f"Log file: {self.log_file}", "INFO")


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Music Library Auto-Sorter - Organize your music collection automatically'
    )
    parser.add_argument(
        '--config',
        type=str,
        default=None,
        help='Path to config.json file (default: ./config.json)'
    )
    parser.add_argument(
        '--genre-mapping',
        type=str,
        default=None,
        help='Path to genre_mapping.json file (default: ./config/genre_mapping.json)'
    )
    parser.add_argument(
        '--version',
        action='version',
        version='Music Auto-Sorter v2.0'
    )

    args = parser.parse_args()

    try:
        sorter = MusicSorter(
            config_path=args.config,
            genre_mapping_path=args.genre_mapping
        )
        sorter.sort_music()
    except ConfigurationError as e:
        print(f"Configuration Error: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nSorting cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
