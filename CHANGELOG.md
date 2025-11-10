# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-11-09

### Added
- Initial release of Music Library Auto-Sorter
- Dual sorting logic using metadata (ID3 tags) and filename analysis
- Support for reading metadata from MP3, M4A, FLAC, WAV, OGG, AAC, WMA files
- MD5-based duplicate file detection
- Automatic junk file removal (desktop.ini, Thumbs.db, album art images)
- Comprehensive timestamped logging system
- JSON-based configuration for genre mappings and artist lists
- Bash launcher script with user-friendly prompts
- Support for 7 music categories: African, Hip-Hop & R&B, Gospel, Blues & Easy Listening, Seasonal, World Music, Compilations
- Intelligent filename conflict resolution (auto-numbering)
- Pre-built configuration with 100+ artist names and genre mappings
- Support for Celestial Church hymns and Nigerian music
- Complete documentation (README, Quick Start, Installation Guide)

### Features
- **Metadata Reading**: Uses mutagen library to extract genre, artist, and album information
- **Filename Pattern Matching**: Falls back to keyword and artist name matching in filenames
- **Duplicate Prevention**: Compares file sizes and MD5 hashes before moving
- **Category System**: 7 pre-configured music categories with customizable mappings
- **Logging**: Detailed operation logs with timestamps and operation results
- **Error Handling**: Graceful error handling with detailed error messages
- **Statistics**: Summary reports showing files processed, moved, duplicates found, etc.

### Supported Formats
- MP3 (.mp3)
- M4A/AAC (.m4a, .aac)
- FLAC (.flac)
- WAV (.wav)
- OGG Vorbis (.ogg)
- WMA (.wma)

### Configuration
- `config/genre_mapping.json`: Complete genre, artist, and keyword mappings
- Configurable junk file patterns
- Configurable supported audio formats
- Easy addition of new categories and artists

### Documentation
- README.md: Comprehensive user guide
- QUICK_START.txt: Fast reference for common tasks
- INSTALL_MUTAGEN.txt: Installation instructions for optional dependency
- Inline code comments and docstrings

### Dependencies
- Python 3.8+
- mutagen (optional but recommended)

### Platform Support
- Linux (primary)
- macOS (compatible)
- Windows with WSL (compatible)

## [Unreleased]

### Planned for v1.1
- Dry-run mode to preview operations without moving files
- Interactive mode for manually categorizing unknown files
- CSV export of sorting reports
- Web-based configuration UI
- Improved error recovery
- Progress bar for large batches

### Planned for v1.2
- Machine learning-based genre detection
- Album-based organization option
- Artist folder hierarchies
- MusicBrainz API integration for metadata enrichment
- Batch metadata editing
- Undo last sorting operation

### Planned for v2.0
- Real-time folder monitoring and auto-sorting
- Desktop GUI application
- Multi-user/multi-library support
- Cloud storage integration (Google Drive, Dropbox, etc.)
- Mobile app companion
- Advanced analytics and library insights

## Version History

### [1.0.0] - 2025-11-09
- Initial public release
- Tested with 1,100+ file music library
- Production-ready for Plex Music libraries

---

## Migration Guide

### From Unsorted to v1.0.0

If you have an existing unsorted music collection:

1. Backup your music library
2. Install Music Auto-Sorter v1.0.0
3. Configure paths in `music_sorter.py` or `sort_music.sh`
4. Run on small batch first (10-20 files)
5. Review logs and results
6. Customize `config/genre_mapping.json` as needed
7. Run on full library
8. Refresh your media server (Plex, Jellyfin, etc.)

---

## Deprecation Notices

None for v1.0.0

---

## Security Updates

None for v1.0.0

---

[1.0.0]: https://github.com/yourusername/music-auto-sorter/releases/tag/v1.0.0
[Unreleased]: https://github.com/yourusername/music-auto-sorter/compare/v1.0.0...HEAD
