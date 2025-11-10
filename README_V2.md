# Music Library Auto-Sorter v2.0 🎵

**Dynamic Configuration Edition** - Works with ANY music library structure!

![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

## 🆕 What's New in v2.0

### **Dynamic & Configurable**
- ✅ **No hardcoded paths** - Configure for your system
- ✅ **Interactive setup wizard** - Easy first-time configuration
- ✅ **18 music categories** - Comprehensive genre coverage (expandable!)
- ✅ **500+ artists included** - Major artists from all genres
- ✅ **Flexible folder structure** - Optional Artist/Album subfolders
- ✅ **Cross-platform ready** - Works on Linux, macOS, Windows/WSL

### **Enhanced Features**
- 🎯 Command-line arguments support
- 📊 Category-based statistics
- 🔧 Configurable junk file handling
- 🎨 Better error handling and logging
- 📝 Detailed configuration validation

## 🚀 Quick Start (New Users)

### 1. Clone or Download

```bash
git clone https://github.com/yourusername/music-auto-sorter.git
cd music-auto-sorter
```

### 2. Run Setup Wizard

```bash
python3 setup.py
```

The wizard will guide you through:
- Music library location
- Category selection
- Sorting preferences
- File handling options

### 3. Sort Your Music

```bash
./sort_music_v2.sh
```

That's it! Your music is organized! 🎉

## 📦 Installation

### Prerequisites

- Python 3.8+ (required)
- `mutagen` library (optional but recommended)

### Install Dependencies

**Option 1: System Package (Ubuntu/Debian)**
```bash
sudo apt update
sudo apt install python3 python3-mutagen
```

**Option 2: Using pip**
```bash
pip3 install mutagen
```

**Option 3: Verify Installation**
```bash
python3 --version  # Should show 3.8 or higher
python3 -c "import mutagen; print('✓ Mutagen installed')"
```

## ⚙️ Configuration

### Interactive Setup (Recommended)

```bash
python3 setup.py
```

The setup wizard creates:
- `config.json` - Your personalized configuration
- `config/genre_mapping.json` - Genre/artist mappings

### Manual Configuration

1. Copy template:
   ```bash
   cp config.template.json config.json
   ```

2. Edit `config.json`:
   ```json
   {
     "paths": {
       "music_library": "/path/to/your/Music",
       "unsorted_folder": "/path/to/your/Music/Unsorted"
     }
   }
   ```

3. Choose genre mapping:
   ```bash
   # Use comprehensive mapping (18 categories, 500+ artists)
   cp config/genre_mapping.expanded.json config/genre_mapping.json

   # OR use basic mapping (existing)
   # config/genre_mapping.json already exists
   ```

## 🎵 Music Categories

### Default Categories (18 total)

1. **African** - Afrobeat, Nigerian, Afropop
2. **Hip-Hop & R&B** - Rap, Trap, R&B
3. **Gospel** - Christian, Worship, CCM
4. **Pop** - Top 40, Dance Pop
5. **Rock** - Classic, Alternative, Indie
6. **Metal** - Heavy, Death, Black Metal
7. **Electronic** - EDM, House, Techno
8. **Classical** - Symphony, Opera, Piano
9. **Jazz** - Bebop, Smooth, Fusion
10. **Blues & Easy Listening** - Soul, Blues
11. **Country** - Contemporary, Bluegrass
12. **Latin** - Salsa, Reggaeton, Bachata
13. **Reggae** - Dancehall, Roots
14. **K-Pop** - Korean Pop
15. **Bollywood** - Indian, Hindi
16. **Seasonal** - Christmas, Holiday
17. **Soundtracks** - Film, Game, OST
18. **Compilations** - Uncategorized

### Customizing Categories

Edit `config.json`:
```json
{
  "categories": {
    "folders": [
      "Your Custom Category",
      "Another Category",
      "..."
    ]
  }
}
```

## 🎯 Usage

### Basic Usage

```bash
# Using bash launcher (recommended)
./sort_music_v2.sh

# Direct Python execution
python3 music_sorter_v2.py
```

### Advanced Usage

```bash
# Custom config file
python3 music_sorter_v2.py --config /path/to/config.json

# Custom genre mapping
python3 music_sorter_v2.py --genre-mapping /path/to/mapping.json

# Show version
python3 music_sorter_v2.py --version
```

## 📁 Folder Structure Options

### Option 1: Flat Structure (Default)
```
Music/
├── African/
│   ├── song1.mp3
│   ├── song2.mp3
├── Hip-Hop & R&B/
│   ├── song3.mp3
```

### Option 2: Artist Folders
Enable in `config.json`:
```json
{
  "sorting": {
    "create_artist_folders": true
  }
}
```

Result:
```
Music/
├── African/
│   ├── Wizkid/
│   │   ├── song1.mp3
│   ├── Davido/
│   │   ├── song2.mp3
```

### Option 3: Artist + Album Folders
```json
{
  "sorting": {
    "create_artist_folders": true,
    "create_album_folders": true
  }
}
```

Result:
```
Music/
├── Hip-Hop & R&B/
│   ├── Drake/
│   │   ├── Certified Lover Boy/
│   │   │   ├── song1.mp3
│   │   ├── Scorpion/
│   │   │   ├── song2.mp3
```

## 🔧 Configuration Reference

### config.json Structure

```json
{
  "paths": {
    "music_library": "Path to music library root",
    "unsorted_folder": "Path to unsorted files",
    "log_directory": "Path for log files"
  },

  "categories": {
    "_enabled": true,
    "folders": ["List", "Of", "Categories"]
  },

  "sorting": {
    "use_metadata": true,           // Read ID3 tags
    "use_filename_analysis": true,  // Analyze filenames
    "default_category": "Compilations",
    "case_sensitive": false,
    "create_artist_folders": false,
    "create_album_folders": false
  },

  "file_handling": {
    "move_files": true,              // true = move, false = copy
    "delete_duplicates": true,
    "handle_junk_files": "delete",   // delete/skip
    "handle_image_files": "delete",  // delete/skip
    "handle_conflicts": "rename"     // rename/skip/overwrite
  },

  "logging": {
    "enabled": true,
    "level": "INFO",
    "console_output": true,
    "create_summary": true
  }
}
```

## 📊 Examples

### Example 1: Default Setup
```bash
python3 setup.py
# Follow wizard prompts
# Choose option 2 (Default categories)
# Enable metadata reading: Yes
# Delete duplicates: Yes
./sort_music_v2.sh
```

### Example 2: Minimalist Setup
```json
{
  "categories": {
    "folders": ["Music", "Compilations"]
  },
  "sorting": {
    "use_metadata": true,
    "use_filename_analysis": false
  }
}
```

### Example 3: Power User Setup
```json
{
  "categories": {
    "folders": [
      "African", "Hip-Hop", "Gospel", "Pop", "Rock",
      "Electronic", "Classical", "Jazz", "Country",
      "Metal", "Reggae", "Latin", "K-Pop", "Soundtracks"
    ]
  },
  "sorting": {
    "use_metadata": true,
    "create_artist_folders": true,
    "create_album_folders": true
  },
  "file_handling": {
    "delete_duplicates": true,
    "handle_conflicts": "rename"
  }
}
```

## 🔄 Migration from v1.0

See [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md) for detailed instructions.

**Quick Migration:**
```bash
# 1. Backup v1.0 config
cp music_sorter.py music_sorter_v1_backup.py

# 2. Run v2.0 setup
python3 setup.py

# 3. Import your existing categories (manual edit of config.json)

# 4. Test with a few files first
./sort_music_v2.sh
```

## 📝 Adding Custom Genres

### Edit genre_mapping.json:

```json
{
  "categories": {
    "Your Custom Category": {
      "genres": ["genre1", "genre2"],
      "artists": ["artist1", "artist2"],
      "keywords": ["keyword1", "keyword2"]
    }
  }
}
```

### Add category folder to config.json:

```json
{
  "categories": {
    "folders": [
      "Existing Category 1",
      "Your Custom Category",  // Add here
      "Existing Category 2"
    ]
  }
}
```

## 🛠️ Troubleshooting

### Configuration Not Found
```bash
# Run setup wizard
python3 setup.py

# OR manually create config
cp config.template.json config.json
# Edit config.json with your paths
```

### Music Directory Not Found
```bash
# Check path in config.json
python3 -c "import json; print(json.load(open('config.json'))['paths']['music_library'])"

# Update path
nano config.json  # or your preferred editor
```

### Metadata Not Working
```bash
# Install mutagen
pip3 install mutagen
# OR
sudo apt install python3-mutagen

# Verify installation
python3 -c "import mutagen; print('✓ OK')"
```

### Categories Not Created
```bash
# Check config.json
python3 -c "import json; print(json.load(open('config.json'))['categories']['folders'])"

# Ensure _enabled is true in categories section
```

## 📚 Documentation

- **README_V2.md** (this file) - v2.0 guide
- **MIGRATION_GUIDE.md** - Upgrade from v1.0
- **INSTALL.md** - Detailed installation
- **config.template.json** - Configuration template
- **config/genre_mapping.expanded.json** - Full genre list

## 🤝 Contributing

Contributions welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md).

### Adding New Genres

1. Fork the repository
2. Edit `config/genre_mapping.expanded.json`
3. Add your genres/artists/keywords
4. Submit pull request

## 📜 License

MIT License - see [LICENSE](LICENSE) file.

## 🙏 Acknowledgments

- [Mutagen](https://mutagen.readthedocs.io/) - Audio metadata library
- All contributors and users
- Music lovers worldwide 🎵

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/music-auto-sorter/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/music-auto-sorter/discussions)
- **Email**: your.email@example.com

---

**Made with ❤️ for music organizers everywhere**

**v2.0 - Dynamic, Flexible, Universal** 🎉
