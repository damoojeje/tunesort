# Migration Guide: v1.0 → v2.0

Complete guide for upgrading from Music Auto-Sorter v1.0 to v2.0

## 🔄 What Changed

### Major Changes in v2.0

1. **Dynamic Configuration**
   - v1.0: Hardcoded paths in Python script
   - v2.0: JSON configuration files

2. **Setup Process**
   - v1.0: Manual path editing in code
   - v2.0: Interactive setup wizard

3. **Genre Mapping**
   - v1.0: 7 categories, ~100 artists
   - v2.0: 18 categories, 500+ artists (expandable)

4. **File Structure**
   - v1.0: Fixed category names
   - v2.0: Customizable categories, optional Artist/Album folders

5. **Script Names**
   - v1.0: `music_sorter.py`, `sort_music.sh`
   - v2.0: `music_sorter_v2.py`, `sort_music_v2.sh`, `setup.py`

## 📊 Feature Comparison

| Feature | v1.0 | v2.0 |
|---------|------|------|
| Configuration | Hardcoded | JSON files |
| Setup | Manual editing | Interactive wizard |
| Categories | 7 fixed | 18 customizable |
| Artists | ~100 | 500+ |
| Path Configuration | In code | In config.json |
| Artist Folders | No | Optional |
| Album Folders | No | Optional |
| Command Args | No | Yes |
| Cross-platform | Limited | Full support |

## 🚀 Migration Steps

### Step 1: Backup v1.0 Configuration

```bash
cd /path/to/music-auto-sorter

# Backup existing scripts
cp music_sorter.py music_sorter_v1_backup.py
cp sort_music.sh sort_music_v1_backup.sh

# Note your current paths
grep "base_music_dir" music_sorter.py
grep "unsorted_dir" music_sorter.py
```

**Write down:**
- Your music library path
- Your unsorted folder path
- Your category names

### Step 2: Run v2.0 Setup Wizard

```bash
# Run interactive setup
python3 setup.py
```

**During setup, provide:**
1. Music library path (same as v1.0)
2. Unsorted folder path (same as v1.0)
3. Category selection:
   - Option 1: All categories (recommended)
   - Option 2: Default categories (similar to v1.0)
   - Option 3: Custom (match your v1.0 setup)

### Step 3: Review Generated Configuration

```bash
# Check config.json
cat config.json

# Check genre mapping
cat config/genre_mapping.json
```

### Step 4: Migrate Custom Categories

If you added custom artists/genres in v1.0:

```bash
# Edit genre mapping
nano config/genre_mapping.json

# Add your custom entries under appropriate categories
```

### Step 5: Test v2.0

```bash
# Test with a few files first
cp /path/to/test/music/*.mp3 /path/to/Unsorted/

# Run v2.0 sorter
./sort_music_v2.sh

# Verify results
ls -R /path/to/Music/

# Check log
cat logs/sort_*.log | tail -50
```

### Step 6: Full Migration

Once testing succeeds:

```bash
# Move all unsorted files
mv /path/to/remaining/unsorted/* /path/to/Unsorted/

# Run full sort
./sort_music_v2.sh

# Refresh media server
# (Plex, Jellyfin, etc.)
```

## 📝 Configuration Mapping

### v1.0 Paths → v2.0 config.json

**v1.0** (in music_sorter.py):
```python
base_music_dir = "/home/user/Music"
unsorted_dir = "/home/user/Music/Unsorted"
config_file = "/path/to/music-auto-sorter/config/genre_mapping.json"
```

**v2.0** (in config.json):
```json
{
  "paths": {
    "music_library": "/home/user/Music",
    "unsorted_folder": "/home/user/Music/Unsorted",
    "log_directory": "./logs"
  }
}
```

### v1.0 Categories → v2.0 Categories

**v1.0 Default Categories:**
- African
- Hip-Hop & R&B
- Gospel
- Blues & Easy Listening
- Seasonal
- World Music
- Compilations

**v2.0 Default Categories (expanded):**
- African
- Hip-Hop & R&B
- Gospel
- Pop *(new)*
- Rock *(new)*
- Metal *(new)*
- Electronic *(new)*
- Classical *(new)*
- Jazz *(new)*
- Blues & Easy Listening
- Country *(new)*
- Latin *(new)*
- Reggae *(new)*
- K-Pop *(new)*
- Bollywood *(new)*
- Seasonal
- Soundtracks *(new)*
- Compilations

**To keep v1.0 categories only:**

Edit `config.json`:
```json
{
  "categories": {
    "folders": [
      "African",
      "Hip-Hop & R&B",
      "Gospel",
      "Blues & Easy Listening",
      "Seasonal",
      "World Music",
      "Compilations"
    ]
  }
}
```

## 🔧 Custom Modifications

### If You Modified v1.0 Code

#### Added Custom Genres

**v1.0** (in config/genre_mapping.json):
```json
{
  "categories": {
    "Your Category": {
      "genres": [...],
      "artists": [...]
    }
  }
}
```

**v2.0** (same file structure):
```json
{
  "categories": {
    "Your Category": {
      "genres": [...],
      "artists": [...],
      "keywords": [...]  // New in v2.0
    }
  }
}
```

Just copy your custom category to v2.0's genre_mapping.json

#### Changed Junk File Patterns

**v1.0** (in genre_mapping.json):
```json
{
  "junk_files": ["desktop.ini", "thumbs.db"]
}
```

**v2.0** (same location, enhanced):
```json
{
  "junk_files": [
    "desktop.ini", "thumbs.db",
    ".jpg", ".png", ".gif"  // Image files now included
  ]
}
```

Copy your customizations to v2.0's config/genre_mapping.json

## ⚙️ Script Usage Changes

### Running the Sorter

**v1.0:**
```bash
cd /path/to/music-auto-sorter
./sort_music.sh
```

**v2.0:**
```bash
cd /path/to/music-auto-sorter
./sort_music_v2.sh

# OR with custom config
python3 music_sorter_v2.py --config /path/to/config.json
```

### Direct Python Execution

**v1.0:**
```bash
python3 music_sorter.py
```

**v2.0:**
```bash
# Default config
python3 music_sorter_v2.py

# Custom config
python3 music_sorter_v2.py --config myconfig.json

# Custom genre mapping
python3 music_sorter_v2.py --genre-mapping mygenres.json
```

## 🆕 New Features in v2.0

### 1. Setup Wizard
```bash
python3 setup.py
```
Interactive configuration - no manual editing needed!

### 2. Command-Line Arguments
```bash
python3 music_sorter_v2.py --help
python3 music_sorter_v2.py --version
python3 music_sorter_v2.py --config custom.json
```

### 3. Artist/Album Folders
```json
{
  "sorting": {
    "create_artist_folders": true,
    "create_album_folders": true
  }
}
```

Creates: `Category/Artist/Album/song.mp3`

### 4. Enhanced Statistics
v2.0 shows files moved per category:
```
Files by Category:
  African: 150 files
  Hip-Hop & R&B: 200 files
  Gospel: 50 files
```

### 5. Better Error Handling
- Configuration validation
- Detailed error messages
- Graceful fallbacks

## 🚧 Breaking Changes

### 1. Script Names Changed

**Old (v1.0):**
- `music_sorter.py`
- `sort_music.sh`

**New (v2.0):**
- `music_sorter_v2.py`
- `sort_music_v2.sh`
- `setup.py`

**Impact:** Update any cron jobs, scripts, or documentation

### 2. Configuration Required

**v1.0:** Worked with hardcoded paths

**v2.0:** Requires config.json

**Solution:** Run `python3 setup.py` or create config.json manually

### 3. Genre Mapping Location

**v1.0:** `config/genre_mapping.json` used directly

**v2.0:** Can use expanded mapping `config/genre_mapping.expanded.json`

**Solution:** Choose during setup or copy your preferred version

## 🔍 Troubleshooting Migration

### Problem: "Configuration file not found"

**Solution:**
```bash
python3 setup.py
# OR
cp config.template.json config.json
nano config.json  # Edit paths
```

### Problem: "My categories are missing"

**Solution:**
```bash
# Add them to config.json
nano config.json

# Under "categories" -> "folders", add your categories
{
  "categories": {
    "folders": [
      "Your Category 1",
      "Your Category 2"
    ]
  }
}
```

### Problem: "Files sorted differently than v1.0"

**Cause:** v2.0 has expanded genre mappings

**Solution:**
1. Use basic mapping instead of expanded
2. OR manually adjust genre_mapping.json to match v1.0

### Problem: "Setup wizard doesn't create config"

**Solution:**
```bash
# Manual config creation
cp config.template.json config.json

# Edit all paths
nano config.json

# Verify JSON is valid
python3 -c "import json; json.load(open('config.json'))"
```

## 📋 Migration Checklist

- [ ] Backup v1.0 scripts
- [ ] Note current paths and categories
- [ ] Run `python3 setup.py`
- [ ] Verify config.json created
- [ ] Review genre_mapping.json
- [ ] Add custom genres/artists (if any)
- [ ] Test with small file batch
- [ ] Verify results
- [ ] Check logs
- [ ] Run full migration
- [ ] Update cron jobs (if any)
- [ ] Update documentation
- [ ] Refresh media server

## 🎯 Best Practices

### 1. Test First
Always test v2.0 with a few files before migrating your entire library

### 2. Backup
Keep v1.0 scripts as backup until v2.0 is confirmed working

### 3. Incremental Migration
Migrate categories one at a time if you have a large library

### 4. Log Review
Check logs after first v2.0 run to ensure proper categorization

### 5. Keep Both Versions
You can run both v1.0 and v2.0 side-by-side:
- v1.0: `./sort_music.sh`
- v2.0: `./sort_music_v2.sh`

## 💡 Tips

### Reusing v1.0 Genre Mappings

If you spent time customizing v1.0's genre_mapping.json:

```bash
# Backup v1.0 mapping
cp config/genre_mapping.json config/genre_mapping_v1_backup.json

# After running v2.0 setup, merge your custom entries
# Edit config/genre_mapping.json and add your custom categories
```

### Gradual Category Addition

Start with v1.0 categories, add more over time:

```json
{
  "categories": {
    "folders": [
      "African",
      "Hip-Hop & R&B",
      "Gospel",
      "Compilations"
      // Add more categories as you organize
    ]
  }
}
```

## 📞 Getting Help

If you encounter issues during migration:

1. Check logs: `cat logs/sort_*.log`
2. Validate config: `python3 -c "import json; json.load(open('config.json'))"`
3. Test setup: `python3 music_sorter_v2.py --help`
4. Open issue on GitHub with:
   - Your config.json (remove personal paths)
   - Error messages
   - Log file excerpt

---

**Migration complete!** 🎉

Welcome to Music Auto-Sorter v2.0 - More powerful, more flexible!
