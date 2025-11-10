#!/bin/bash
#
# Music Library Auto-Sorter v2.0 - Dynamic Configuration Launcher
# Sorts music files using configurable paths and preferences
#

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
MAGENTA='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Directories
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_FILE="$SCRIPT_DIR/config.json"
SETUP_SCRIPT="$SCRIPT_DIR/setup.py"
SORTER_SCRIPT="$SCRIPT_DIR/music_sorter_v2.py"

# Print banner
echo -e "${BLUE}========================================================================${NC}"
echo -e "${BLUE}          Music Library Auto-Sorter v2.0${NC}"
echo -e "${BLUE}          Dynamic Configuration Edition${NC}"
echo -e "${BLUE}========================================================================${NC}"
echo ""

# Check if configuration exists
if [ ! -f "$CONFIG_FILE" ]; then
    echo -e "${YELLOW}⚠️  Configuration file not found!${NC}"
    echo -e "${CYAN}ℹ️  config.json does not exist in $SCRIPT_DIR${NC}"
    echo ""
    echo -e "${GREEN}Would you like to run the setup wizard to configure the sorter?${NC}"
    read -p "Run setup wizard? (y/n): " -n 1 -r
    echo ""

    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo -e "${CYAN}🔧 Starting setup wizard...${NC}"
        echo ""
        python3 "$SETUP_SCRIPT"

        # Check if setup was successful
        if [ ! -f "$CONFIG_FILE" ]; then
            echo ""
            echo -e "${RED}❌ Setup was not completed. Exiting.${NC}"
            echo -e "${CYAN}ℹ️  Run './setup.py' to configure later${NC}"
            exit 1
        fi

        echo ""
        echo -e "${GREEN}✅ Setup complete! Continuing with sort...${NC}"
        echo ""
        sleep 2
    else
        echo ""
        echo -e "${RED}❌ Cannot proceed without configuration.${NC}"
        echo ""
        echo -e "${CYAN}To configure manually:${NC}"
        echo -e "  1. Copy ${YELLOW}config.template.json${NC} to ${YELLOW}config.json${NC}"
        echo -e "  2. Edit config.json with your paths"
        echo -e "  3. Run this script again"
        echo ""
        echo -e "${CYAN}Or run the setup wizard:${NC}"
        echo -e "  ${YELLOW}python3 setup.py${NC}"
        echo ""
        exit 1
    fi
fi

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ ERROR: Python 3 is not installed!${NC}"
    echo -e "${CYAN}Please install Python 3 first.${NC}"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo -e "${CYAN}ℹ️  Python version: ${PYTHON_VERSION}${NC}"

# Check if mutagen is installed (optional but recommended)
if ! python3 -c "import mutagen" 2>/dev/null; then
    echo -e "${YELLOW}⚠️  mutagen library not found${NC}"
    echo -e "${CYAN}For better sorting (reads ID3 tags), install with:${NC}"
    echo -e "  ${YELLOW}pip3 install mutagen${NC}"
    echo -e "  ${YELLOW}# OR${NC}"
    echo -e "  ${YELLOW}sudo apt install python3-mutagen${NC}"
    echo ""
    echo -e "${CYAN}Proceeding with filename-only analysis...${NC}"
    echo ""
    sleep 2
fi

# Read configuration to get paths
echo -e "${CYAN}📖 Reading configuration...${NC}"

# Extract paths using Python (safer than trying to parse JSON in bash)
MUSIC_DIR=$(python3 -c "import json; print(json.load(open('$CONFIG_FILE'))['paths']['music_library'])" 2>/dev/null)
UNSORTED_DIR=$(python3 -c "import json; print(json.load(open('$CONFIG_FILE'))['paths']['unsorted_folder'])" 2>/dev/null)

if [ -z "$MUSIC_DIR" ] || [ -z "$UNSORTED_DIR" ]; then
    echo -e "${RED}❌ ERROR: Could not read paths from config.json${NC}"
    echo -e "${CYAN}Please check your configuration file${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Configuration loaded${NC}"
echo -e "${CYAN}   Music Library: ${MUSIC_DIR}${NC}"
echo -e "${CYAN}   Unsorted Folder: ${UNSORTED_DIR}${NC}"
echo ""

# Check if music directory exists
if [ ! -d "$MUSIC_DIR" ]; then
    echo -e "${RED}❌ ERROR: Music library directory does not exist!${NC}"
    echo -e "${CYAN}   Path: $MUSIC_DIR${NC}"
    echo -e "${YELLOW}Please update the path in config.json${NC}"
    exit 1
fi

# Create unsorted directory if it doesn't exist
if [ ! -d "$UNSORTED_DIR" ]; then
    echo -e "${YELLOW}📁 Creating unsorted directory...${NC}"
    mkdir -p "$UNSORTED_DIR"
fi

# Count files in unsorted directory
file_count=$(find "$UNSORTED_DIR" -type f 2>/dev/null | wc -l)

if [ "$file_count" -eq 0 ]; then
    echo -e "${YELLOW}📂 Unsorted folder is empty - nothing to sort!${NC}"
    echo -e "${GREEN}✓ No files found in: $UNSORTED_DIR${NC}"
    echo ""
    echo -e "${CYAN}💡 To use the sorter:${NC}"
    echo -e "  1. Place music files in: ${YELLOW}$UNSORTED_DIR${NC}"
    echo -e "  2. Run this script again: ${YELLOW}./sort_music_v2.sh${NC}"
    echo ""
    exit 0
fi

echo -e "${GREEN}📊 Found ${file_count} files to process${NC}"
echo ""

# Confirm before proceeding
echo -e "${YELLOW}⚠️  This will sort music files from Unsorted into categorized folders.${NC}"
echo -e "${YELLOW}   Files will be MOVED (not copied) to their destinations.${NC}"
echo ""
read -p "Continue? (y/n): " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${RED}❌ Aborted by user.${NC}"
    exit 0
fi

echo ""
echo -e "${GREEN}🚀 Starting music sorting...${NC}"
echo ""

# Run the Python sorter with configuration
python3 "$SORTER_SCRIPT" --config "$CONFIG_FILE"

# Check exit status
if [ $? -eq 0 ]; then
    echo ""
    echo -e "${GREEN}========================================================================${NC}"
    echo -e "${GREEN}✅ Sorting completed successfully!${NC}"
    echo -e "${GREEN}========================================================================${NC}"
    echo ""

    # Show log location
    LATEST_LOG=$(ls -t "$SCRIPT_DIR/logs"/sort_*.log 2>/dev/null | head -1)
    if [ -n "$LATEST_LOG" ]; then
        echo -e "${CYAN}📝 Log file: ${LATEST_LOG}${NC}"
        echo ""

        # Show summary from log if available
        if grep -q "Sorting Complete - Summary" "$LATEST_LOG"; then
            echo -e "${CYAN}📊 Summary:${NC}"
            sed -n '/Sorting Complete - Summary/,/Log file:/p' "$LATEST_LOG" | grep -E "Files processed|Files moved|Duplicates|Junk files|Errors|by Category" | sed 's/\[.*\] \[INFO\] /  /'
            echo ""
        fi
    fi

    echo -e "${YELLOW}💡 Remember to refresh your media server (Plex, Jellyfin, etc.)${NC}"
    echo ""
else
    echo ""
    echo -e "${RED}========================================================================${NC}"
    echo -e "${RED}❌ Sorting completed with errors!${NC}"
    echo -e "${RED}========================================================================${NC}"
    echo ""

    LATEST_LOG=$(ls -t "$SCRIPT_DIR/logs"/sort_*.log 2>/dev/null | head -1)
    if [ -n "$LATEST_LOG" ]; then
        echo -e "${CYAN}📝 Check the log file for details: ${LATEST_LOG}${NC}"
        echo ""
        echo -e "${CYAN}Last 10 log entries:${NC}"
        tail -10 "$LATEST_LOG"
    fi
    echo ""
    exit 1
fi
