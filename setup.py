#!/usr/bin/env python3
"""
Music Library Auto-Sorter - Setup Wizard
Interactive configuration wizard for first-time setup

Run this script to configure your music library paths and preferences
"""

import json
import sys
from pathlib import Path


class SetupWizard:
    """Interactive setup wizard for Music Auto-Sorter"""

    def __init__(self):
        self.script_dir = Path(__file__).parent.absolute()
        self.config_template = self.script_dir / "config.template.json"
        self.config_output = self.script_dir / "config.json"
        self.genre_mapping_expanded = self.script_dir / "config" / "genre_mapping.expanded.json"
        self.genre_mapping_output = self.script_dir / "config" / "genre_mapping.json"

    def print_header(self, text):
        """Print formatted header"""
        print("\n" + "=" * 70)
        print(f"  {text}")
        print("=" * 70)

    def print_info(self, text):
        """Print info message"""
        print(f"ℹ️  {text}")

    def print_success(self, text):
        """Print success message"""
        print(f"✅ {text}")

    def print_warning(self, text):
        """Print warning message"""
        print(f"⚠️  {text}")

    def get_input(self, prompt, default=None, validate_path=False):
        """Get user input with optional default and validation"""
        if default:
            prompt = f"{prompt} [{default}]: "
        else:
            prompt = f"{prompt}: "

        while True:
            user_input = input(prompt).strip()

            # Use default if no input
            if not user_input and default:
                user_input = default

            # Validate path if requested
            if validate_path and user_input:
                path = Path(user_input).expanduser()
                if not path.exists():
                    create = input(f"    Path doesn't exist. Create it? (y/n): ").strip().lower()
                    if create == 'y':
                        try:
                            path.mkdir(parents=True, exist_ok=True)
                            self.print_success(f"Created: {path}")
                            return str(path)
                        except Exception as e:
                            self.print_warning(f"Could not create path: {e}")
                            continue
                    else:
                        self.print_info("Please enter an existing path or allow creation")
                        continue
                return str(path)

            if user_input:
                return user_input

            if default is None:
                self.print_warning("This field is required. Please enter a value.")

    def get_yes_no(self, prompt, default=True):
        """Get yes/no answer"""
        default_str = "Y/n" if default else "y/N"
        response = input(f"{prompt} [{default_str}]: ").strip().lower()

        if not response:
            return default

        return response in ['y', 'yes']

    def select_categories(self):
        """Let user select which music categories to use"""
        self.print_header("Music Category Selection")

        print("\nAvailable categories (from expanded genre mapping):")
        print("1. Use ALL categories (recommended for comprehensive library)")
        print("2. Use DEFAULT categories (African, Gospel, Hip-Hop, Pop, Rock, etc.)")
        print("3. Custom selection")

        choice = self.get_input("\nSelect option (1-3)", default="2")

        if choice == "1":
            # Load all categories from expanded mapping
            if self.genre_mapping_expanded.exists():
                with open(self.genre_mapping_expanded, 'r') as f:
                    expanded = json.load(f)
                    return list(expanded['categories'].keys())
            else:
                self.print_warning("Expanded mapping not found, using defaults")
                return self.get_default_categories()

        elif choice == "2":
            return self.get_default_categories()

        else:  # Custom selection
            categories = []
            self.print_info("\nEnter category names (one per line, empty line to finish):")
            while True:
                cat = input("  Category: ").strip()
                if not cat:
                    break
                categories.append(cat)

            if not categories:
                self.print_warning("No categories entered, using defaults")
                return self.get_default_categories()

            return categories

    def get_default_categories(self):
        """Return default category list"""
        return [
            "African",
            "Hip-Hop & R&B",
            "Gospel",
            "Pop",
            "Rock",
            "Electronic",
            "Classical",
            "Jazz",
            "Blues & Easy Listening",
            "Country",
            "Latin",
            "Reggae",
            "K-Pop",
            "Bollywood",
            "Seasonal",
            "Soundtracks",
            "Compilations"
        ]

    def run(self):
        """Run the setup wizard"""
        self.print_header("Music Library Auto-Sorter - Setup Wizard")

        print("\nWelcome! This wizard will help you configure the Music Auto-Sorter.")
        print("You can press Ctrl+C at any time to cancel.")
        print("\nLet's get started!\n")

        try:
            # Step 1: Music Library Path
            self.print_header("Step 1: Music Library Location")
            self.print_info("Where is your main music library located?")
            self.print_info("Example: /home/username/Music or ~/Music")

            music_library = self.get_input(
                "\nMusic library path",
                default=str(Path.home() / "Music"),
                validate_path=True
            )

            # Step 2: Unsorted Folder
            self.print_header("Step 2: Unsorted Folder")
            self.print_info("Where should new/unsorted music files be placed?")
            self.print_info("This folder will be scanned for files to sort")

            default_unsorted = str(Path(music_library) / "Unsorted")
            unsorted_folder = self.get_input(
                "\nUnsorted folder path",
                default=default_unsorted,
                validate_path=True
            )

            # Step 3: Log Directory
            self.print_header("Step 3: Log Directory")
            self.print_info("Where should log files be saved?")

            log_directory = self.get_input(
                "\nLog directory path",
                default="./logs",
                validate_path=False
            )

            # Step 4: Categories
            categories = self.select_categories()

            # Step 5: Sorting Preferences
            self.print_header("Step 4: Sorting Preferences")

            use_metadata = self.get_yes_no(
                "\nUse metadata (ID3 tags) for sorting? (Recommended)",
                default=True
            )

            if not use_metadata:
                self.print_warning("Metadata disabled. Will use filename analysis only.")

            use_filename = self.get_yes_no(
                "Use filename analysis as fallback?",
                default=True
            )

            create_artist_folders = self.get_yes_no(
                "Create Artist subfolders? (e.g., Hip-Hop/Drake/song.mp3)",
                default=False
            )

            create_album_folders = self.get_yes_no(
                "Create Album subfolders? (requires Artist folders)",
                default=False
            )

            if create_album_folders and not create_artist_folders:
                self.print_warning("Album folders require Artist folders. Enabling both.")
                create_artist_folders = True

            # Step 6: File Handling
            self.print_header("Step 5: File Handling")

            delete_duplicates = self.get_yes_no(
                "\nDelete duplicate files?",
                default=True
            )

            delete_junk = self.get_yes_no(
                "Delete junk files (desktop.ini, Thumbs.db, etc.)?",
                default=True
            )

            delete_images = self.get_yes_no(
                "Delete image files (album art, covers)?",
                default=True
            )

            # Step 7: Genre Mapping
            self.print_header("Step 6: Genre Mapping")

            print("\nWhich genre mapping would you like to use?")
            print("1. Expanded mapping (18 categories, 500+ artists) - Recommended")
            print("2. Basic mapping (7 categories, 100+ artists)")
            print("3. Custom/Existing mapping")

            mapping_choice = self.get_input("\nSelect option (1-3)", default="1")

            # Build configuration
            config = {
                "paths": {
                    "music_library": music_library,
                    "unsorted_folder": unsorted_folder,
                    "log_directory": log_directory
                },
                "categories": {
                    "_enabled": True,
                    "_comment": "Music categories - folders will be auto-created",
                    "folders": categories
                },
                "sorting": {
                    "use_metadata": use_metadata,
                    "use_filename_analysis": use_filename,
                    "default_category": "Compilations",
                    "case_sensitive": False,
                    "create_artist_folders": create_artist_folders,
                    "create_album_folders": create_album_folders
                },
                "file_handling": {
                    "move_files": True,
                    "delete_duplicates": delete_duplicates,
                    "handle_junk_files": "delete" if delete_junk else "skip",
                    "handle_image_files": "delete" if delete_images else "skip",
                    "handle_conflicts": "rename"
                },
                "logging": {
                    "enabled": True,
                    "level": "INFO",
                    "console_output": True,
                    "create_summary": True
                }
            }

            # Save configuration
            self.print_header("Saving Configuration")

            with open(self.config_output, 'w') as f:
                json.dump(config, f, indent=2)

            self.print_success(f"Configuration saved to: {self.config_output}")

            # Handle genre mapping
            if mapping_choice == "1":
                # Use expanded mapping
                if self.genre_mapping_expanded.exists():
                    import shutil
                    shutil.copy(self.genre_mapping_expanded, self.genre_mapping_output)
                    self.print_success(f"Using expanded genre mapping (18 categories)")
                else:
                    self.print_warning("Expanded mapping not found. Please configure manually.")

            elif mapping_choice == "2":
                # Basic mapping - user needs to configure
                self.print_info("Using basic genre mapping from existing file")

            # Final summary
            self.print_header("Setup Complete!")

            print("\n📋 Configuration Summary:")
            print(f"  Music Library: {music_library}")
            print(f"  Unsorted Folder: {unsorted_folder}")
            print(f"  Categories: {len(categories)} categories")
            print(f"  Metadata Sorting: {'Enabled' if use_metadata else 'Disabled'}")
            print(f"  Filename Analysis: {'Enabled' if use_filename else 'Disabled'}")
            print(f"  Delete Duplicates: {'Yes' if delete_duplicates else 'No'}")
            print(f"  Delete Junk Files: {'Yes' if delete_junk else 'No'}")

            print("\n🚀 Next Steps:")
            print("  1. Review config.json if you want to make changes")
            print("  2. Review config/genre_mapping.json to customize genres/artists")
            print(f"  3. Place music files in: {unsorted_folder}")
            print("  4. Run: ./sort_music.sh")

            print("\n✨ You're all set! Happy organizing!\n")

        except KeyboardInterrupt:
            print("\n\n❌ Setup cancelled by user")
            sys.exit(1)
        except Exception as e:
            print(f"\n\n❌ Setup error: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)


def main():
    """Main entry point"""
    wizard = SetupWizard()
    wizard.run()


if __name__ == "__main__":
    main()
