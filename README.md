# 🎵 Music Library Auto-Sorter

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

An intelligent, automated music library organizer that sorts your music collection into categorized directories using metadata (ID3 tags) and smart filename analysis. Perfect for maintaining clean, well-organized music libraries for Plex, Jellyfin, or any media server.

## ✨ Features

- **🎯 Dual Sorting Logic**: Reads ID3 tags (genre, artist, album) and analyzes filenames
- **🔍 Smart Duplicate Detection**: MD5 hash comparison prevents duplicate files
- **🧹 Auto-Cleanup**: Removes junk files (desktop.ini, Thumbs.db, album art images)
- **📊 Comprehensive Logging**: Detailed timestamped logs for every operation
- **⚙️ Highly Configurable**: JSON-based genre mappings and artist lists
- **🚀 Production Ready**: Battle-tested with 1,000+ file library
- **🎨 Plex Optimized**: Organized structure perfect for Plex Music libraries

## 📋 Table of Contents

- [Features](#-features)
- [Quick Start](#-quick-start)
- [Installation](#-installation)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [How It Works](#-how-it-works)
- [Music Categories](#-music-categories)
- [Examples](#-examples)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- `mutagen` library (optional but highly recommended)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/music-auto-sorter.git
cd music-auto-sorter

# Install dependencies (optional but recommended)
pip3 install mutagen
# OR
sudo apt install python3-mutagen

# Make scripts executable
chmod +x sort_music.sh music_sorter.py
```

### Basic Usage

```bash
# 1. Drop your unsorted music files into the Unsorted folder
cp /path/to/your/music/* /path/to/Music/Unsorted/

# 2. Run the sorter
./sort_music.sh

# 3. Files are automatically organized into categories!
```

## 📦 Installation

### System Requirements

- **Operating System**: Linux, macOS, or Windows (with WSL)
- **Python Version**: 3.8+
- **Disk Space**: Minimal (< 1MB for tool, variable for music)

### Step-by-Step Installation

#### 1. Clone Repository

```bash
git clone https://github.com/yourusername/music-auto-sorter.git
cd music-auto-sorter
```

#### 2. Install Python Dependencies

**Option A: Using pip (Recommended)**
```bash
pip3 install mutagen
```

**Option B: Using system package manager (Debian/Ubuntu)**
```bash
sudo apt update
sudo apt install python3-mutagen
```

**Option C: Using virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install mutagen
```

#### 3. Configure Paths

Edit the paths in `music_sorter.py` (lines 239-241) to match your setup:

```python
base_music_dir = "/path/to/your/Music"
unsorted_dir = "/path/to/your/Music/Unsorted"
config_file = "/path/to/media_tooling/config/genre_mapping.json"
```

Or use the provided `sort_music.sh` script and update paths there.

#### 4. Verify Installation

```bash
# Check Python version
python3 --version

# Check mutagen installation
python3 -c "import mutagen; print('✓ Mutagen installed')"

# Test run (dry-run mode recommended first)
./sort_music.sh
```

## 🎯 Usage

### Basic Workflow

1. **Drop Files**: Place unsorted music in the `Unsorted` folder
2. **Run Sorter**: Execute `./sort_music.sh`
3. **Review Logs**: Check logs in `logs/` directory
4. **Refresh Media Server**: Update your Plex/Jellyfin library

### Command Line

```bash
# Interactive mode with confirmation
./sort_music.sh

# Direct Python execution
python3 music_sorter.py

# From any directory
/path/to/media_tooling/sort_music.sh
```

### Directory Structure

```
music-auto-sorter/
├── music_sorter.py          # Main sorting engine
├── sort_music.sh            # Bash launcher script
├── README.md                # This file
├── CHANGELOG.md             # Version history
├── LICENSE                  # MIT License
├── config/
│   └── genre_mapping.json   # Genre/artist configuration
└── logs/
    └── sort_YYYYMMDD_HHMMSS.log  # Timestamped logs
```

## ⚙️ Configuration

### Genre Mapping File

The `config/genre_mapping.json` file controls categorization logic:

```json
{
  "categories": {
    "Your Category Name": {
      "genres": ["genre1", "genre2"],        // Metadata genres
      "artists": ["artist1", "artist2"],     // Artist names
      "keywords": ["keyword1", "keyword2"]   // Filename keywords
    }
  },
  "junk_files": ["desktop.ini", "thumbs.db"],
  "supported_formats": [".mp3", ".m4a", ".flac"]
}
```

### Adding Custom Categories

1. Open `config/genre_mapping.json`
2. Add your category under `"categories"`:

```json
"Electronic": {
  "genres": ["electronic", "edm", "house", "techno"],
  "artists": ["daft punk", "deadmau5", "avicii"],
  "keywords": ["remix", "club", "dance"]
}
```

3. Create the target directory: `mkdir -p /path/to/Music/Electronic`
4. Run the sorter

### Adding Artists to Existing Categories

```json
"African": {
  "artists": [
    "wizkid",
    "davido",
    "burna boy",
    "your_new_artist"  // Add here
  ]
}
```

### Customizing Junk File Detection

```json
"junk_files": [
  "desktop.ini",
  "thumbs.db",
  ".jpg",           // Remove all image files
  "backup",         // Remove backup files
  "your_pattern"    // Add custom patterns
]
```

## 🔧 How It Works

### Sorting Algorithm

```
1. Scan Unsorted folder for audio files
2. For each file:
   ├─ Check if junk file → Delete
   ├─ Read metadata (ID3 tags)
   │  ├─ Extract genre, artist, album
   │  └─ Match against category rules
   ├─ If no metadata match:
   │  ├─ Analyze filename patterns
   │  └─ Match keywords and artist names
   ├─ Categorize file (or default to Compilations)
   ├─ Check for duplicates (MD5 hash)
   │  ├─ If duplicate → Delete from Unsorted
   │  └─ If unique → Move to category
   └─ Log operation details
3. Generate summary report
```

### Metadata Reading (with mutagen)

The tool reads embedded metadata using the mutagen library:

- **MP3**: ID3v2 tags (genre, artist, album, title)
- **M4A/AAC**: MP4 metadata
- **FLAC**: Vorbis comments
- **OGG**: Vorbis comments
- **WMA**: ASF metadata

### Filename Analysis (fallback)

When metadata is unavailable or incomplete:

1. Converts filename to lowercase
2. Searches for genre keywords
3. Searches for artist names
4. Matches against configured patterns
5. Assigns to best-matching category

### Duplicate Detection

Uses MD5 hashing for exact duplicate detection:

1. Quick size check first (fast)
2. Full MD5 hash comparison (accurate)
3. Deletes duplicate from Unsorted
4. Logs duplicate detection

## 🎵 Music Categories

Default categories included:

### 1. African
**Genres**: Afrobeat, Afropop, Highlife, Nigerian
**Artists**: Wizkid, Davido, Burna Boy, Asa, P-Square
**Subdirectories**:
- `Asa/` - Asa albums
- `CANTATA/` - Cantata music
- `Celestial Church Hymns/` - Religious hymns
- `Nigerian Artists/` - General Nigerian music

### 2. Hip-Hop & R&B
**Genres**: Hip-Hop, Rap, R&B, Trap
**Artists**: Drake, J.Cole, Rick Ross, Nicki Minaj, The Weeknd
**Subdirectories**:
- `J.Cole - Born Sinner/` - Album
- `Rick Ross - Mastermind/` - Album
- Various singles

### 3. Gospel
**Genres**: Gospel, Christian, Worship
**Artists**: Hillsong United, Casting Crowns, MercyMe
**Subdirectories**:
- `Hillsong United/` - Artist albums
- `WOW Hits 2012/` - Compilation
- `Contemporary Christian/` - Singles

### 4. Blues & Easy Listening
**Genres**: Blues, Jazz, Soul, Pop, Ballad
**Artists**: Westlife, Celine Dion, Michael Jackson, Enya
**Content**: Pop ballads, soul music, easy listening

### 5. Seasonal
**Genres**: Christmas, Holiday
**Content**: Christmas carols, holiday music
**Subdirectories**: `Christmas/`

### 6. World Music
**Genres**: Indian, Bollywood, Reggae, Latin
**Content**: International music
**Subdirectories**: `Indian/`

### 7. Compilations
**Purpose**: Fallback for unrecognized files
**Content**: Files that don't match any category

## 📝 Examples

### Example 1: Nigerian Music (Metadata)

**Input File**: `Wizkid - Essence.mp3`

**Metadata**:
```
Genre: Afrobeats
Artist: Wizkid
Album: Made in Lagos
```

**Process**:
1. Read ID3 tags
2. Match "Afrobeats" genre → African category
3. Match "Wizkid" artist → African category
4. Check for duplicates → None found

**Output**: `/Music/African/Nigerian Artists/Wizkid - Essence.mp3`

**Log**:
```
[2025-11-09 14:30:15] [INFO] Categorized by metadata: Wizkid - Essence.mp3 -> African (Genre: Afrobeats, Artist: Wizkid)
[2025-11-09 14:30:15] [SUCCESS] Moved: Wizkid - Essence.mp3 -> African/Nigerian Artists/Wizkid - Essence.mp3
```

### Example 2: Gospel Music (Metadata)

**Input File**: `Oceans.mp3`

**Metadata**:
```
Genre: Christian
Artist: Hillsong United
Album: Zion
```

**Process**:
1. Read ID3 tags
2. Match "Christian" genre → Gospel category
3. Match "Hillsong United" artist → Gospel category

**Output**: `/Music/Gospel/Hillsong United/Oceans.mp3`

### Example 3: Filename Analysis (No Metadata)

**Input File**: `9ice pete-pete.aac`

**Metadata**: None/Missing

**Process**:
1. Metadata empty → Fallback to filename analysis
2. Search filename: "9ice pete-pete"
3. Match "9ice" in African artists list
4. Categorize as African

**Output**: `/Music/African/Nigerian Artists/9ice pete-pete.aac`

**Log**:
```
[2025-11-09 14:31:20] [INFO] Categorized by filename: 9ice pete-pete.aac -> African
[2025-11-09 14:31:20] [SUCCESS] Moved: 9ice pete-pete.aac -> African/Nigerian Artists/9ice pete-pete.aac
```

### Example 4: Duplicate Detection

**Input File**: `Song.mp3` (duplicate)

**Existing File**: `/Music/African/Nigerian Artists/Song.mp3`

**Process**:
1. Read metadata/filename
2. Categorize as African
3. Destination path: `/Music/African/Nigerian Artists/Song.mp3`
4. File exists → Compare MD5 hashes
5. Hashes match → Delete duplicate from Unsorted

**Log**:
```
[2025-11-09 14:32:10] [INFO] Duplicate found: Song.mp3 already exists in African
[2025-11-09 14:32:10] [SUCCESS] Duplicate deleted from Unsorted
```

### Example 5: Junk File Removal

**Input Files**:
- `desktop.ini`
- `Thumbs.db`
- `AlbumArtSmall.jpg`

**Process**:
1. Scan files
2. Match against junk file patterns
3. Delete immediately

**Log**:
```
[2025-11-09 14:33:00] [INFO] Deleted junk file: desktop.ini
[2025-11-09 14:33:00] [INFO] Deleted junk file: Thumbs.db
[2025-11-09 14:33:00] [INFO] Deleted junk file: AlbumArtSmall.jpg
```

### Example 6: Unknown File

**Input File**: `random_audio_file.mp3`

**Metadata**: None
**Filename**: No matches

**Process**:
1. Metadata empty
2. Filename has no keyword matches
3. Default to Compilations category

**Output**: `/Music/Compilations/random_audio_file.mp3`

**Log**:
```
[2025-11-09 14:34:15] [INFO] Could not categorize: random_audio_file.mp3 -> Compilations (default)
[2025-11-09 14:34:15] [SUCCESS] Moved: random_audio_file.mp3 -> Compilations/random_audio_file.mp3
```

## 📊 Logging

### Log File Format

Every sorting operation creates a timestamped log:

**Location**: `logs/sort_20251109_143045.log`

**Example Log**:

```
[2025-11-09 14:30:15] [INFO] ================================================================================
[2025-11-09 14:30:15] [INFO] Music Sorting Started
[2025-11-09 14:30:15] [INFO] ================================================================================
[2025-11-09 14:30:15] [INFO] Source: /home/user/Music/Unsorted
[2025-11-09 14:30:15] [INFO] Destination: /home/user/Music
[2025-11-09 14:30:15] [INFO] Metadata reading: Enabled
[2025-11-09 14:30:15] [INFO] ================================================================================
[2025-11-09 14:30:15] [INFO] Found 50 files to process
[2025-11-09 14:30:15] [INFO] ================================================================================
[2025-11-09 14:30:16] [INFO] [1/50] Processing: Wizkid - Essence.mp3
[2025-11-09 14:30:16] [INFO] Categorized by metadata: Wizkid - Essence.mp3 -> African (Genre: Afrobeats, Artist: Wizkid)
[2025-11-09 14:30:16] [SUCCESS] Moved: Wizkid - Essence.mp3 -> African/Nigerian Artists/Wizkid - Essence.mp3
[2025-11-09 14:30:17] [INFO] [2/50] Processing: desktop.ini
[2025-11-09 14:30:17] [INFO] Deleted junk file: desktop.ini
...
[2025-11-09 14:35:20] [INFO] ================================================================================
[2025-11-09 14:35:20] [INFO] Sorting Complete - Summary
[2025-11-09 14:35:20] [INFO] ================================================================================
[2025-11-09 14:35:20] [INFO] Files processed: 50
[2025-11-09 14:35:20] [INFO] Files moved: 45
[2025-11-09 14:35:20] [INFO] Duplicates found: 2
[2025-11-09 14:35:20] [INFO] Junk files deleted: 3
[2025-11-09 14:35:20] [INFO] Errors: 0
[2025-11-09 14:35:20] [INFO] ================================================================================
```

### Log Levels

- **INFO**: Normal operation information
- **SUCCESS**: Successful file operations
- **WARNING**: Non-critical issues (metadata read failures, etc.)
- **ERROR**: Critical errors (file move failures, etc.)

## 🛠️ Troubleshooting

### Common Issues

#### 1. Permission Denied

**Error**: `bash: ./sort_music.sh: Permission denied`

**Solution**:
```bash
chmod +x sort_music.sh music_sorter.py
```

#### 2. Python Not Found

**Error**: `python3: command not found`

**Solution** (Debian/Ubuntu):
```bash
sudo apt update
sudo apt install python3
```

#### 3. Mutagen Not Found

**Warning**: `WARNING: mutagen library not found`

**Impact**: Script works but only uses filename analysis

**Solution**:
```bash
pip3 install mutagen
# OR
sudo apt install python3-mutagen
```

#### 4. Files Not Sorting Correctly

**Symptoms**: Files going to wrong categories or Compilations

**Diagnosis**:
1. Check log file: `cat logs/sort_*.log`
2. Check file metadata: `python3 -c "from mutagen import File; print(File('yourfile.mp3'))"`
3. Review `config/genre_mapping.json`

**Solutions**:
- Add artist to `genre_mapping.json`
- Add keywords to category
- Update metadata using a tag editor (MusicBrainz Picard, Mp3tag, etc.)

#### 5. Script Errors During Execution

**Check logs**:
```bash
tail -50 logs/sort_*.log
```

**Common causes**:
- Corrupted audio files
- Insufficient disk space
- File permission issues

**Solutions**:
- Check disk space: `df -h`
- Check file permissions: `ls -l Unsorted/`
- Verify file integrity

#### 6. Duplicates Not Detected

**Cause**: Files have different sizes/content despite same name

**This is correct behavior**: Only exact duplicates (same MD5 hash) are detected

**Manual check**:
```bash
md5sum file1.mp3 file2.mp3
```

### Getting Help

1. **Check logs**: `logs/` directory contains detailed operation logs
2. **Review documentation**: This README and `README.md` in tool directory
3. **Test with small batch**: Run on 5-10 files first
4. **Open issue**: Report bugs on GitHub Issues page

## 🧪 Testing

### Test with Sample Files

```bash
# Create test directory
mkdir -p test_unsorted

# Copy a few files
cp /path/to/some/music/*.mp3 test_unsorted/

# Update paths in music_sorter.py to use test_unsorted
# Run sorter
./sort_music.sh

# Review results
ls -R /path/to/Music/
cat logs/sort_*.log
```

### Verify Metadata Reading

```bash
python3 << EOF
from mutagen import File
audio = File('your_file.mp3')
print("Metadata:", audio)
print("Genre:", audio.get('genre', 'N/A'))
print("Artist:", audio.get('artist', 'N/A'))
EOF
```

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### How to Contribute

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Test thoroughly
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

### Areas for Contribution

- Additional music categories
- Support for more audio formats
- Machine learning genre detection
- GUI interface
- Windows native support
- Docker containerization
- Unit tests

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Mutagen](https://mutagen.readthedocs.io/) - Python audio metadata library
- [Plex](https://www.plex.tv/) - Media server inspiration
- All contributors and users

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/music-auto-sorter/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/music-auto-sorter/discussions)

## 🗺️ Roadmap

### v1.1 (Planned)
- [ ] Dry-run mode (preview without moving)
- [ ] Interactive mode for unknown files
- [ ] Export sorting report to CSV
- [ ] Web UI for configuration

### v1.2 (Future)
- [ ] Machine learning genre detection
- [ ] Album-based organization option
- [ ] Artist folder structure
- [ ] Integration with MusicBrainz API

### v2.0 (Vision)
- [ ] Real-time folder monitoring
- [ ] GUI application
- [ ] Multi-user support
- [ ] Cloud storage integration

---

**Made with ❤️ for music lovers and data organizers**

**Star ⭐ this repo if you found it helpful!**
