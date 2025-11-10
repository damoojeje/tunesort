# Contributing to Music Library Auto-Sorter

Thank you for considering contributing to Music Library Auto-Sorter! This document provides guidelines and instructions for contributing.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Commit Guidelines](#commit-guidelines)
- [Pull Request Process](#pull-request-process)
- [Testing](#testing)
- [Documentation](#documentation)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive experience for everyone. We expect all contributors to:

- Be respectful and considerate
- Accept constructive criticism gracefully
- Focus on what's best for the community
- Show empathy towards others

### Unacceptable Behavior

- Harassment, discrimination, or offensive comments
- Trolling, insulting/derogatory comments
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

## How Can I Contribute?

### Reporting Bugs

Before submitting a bug report:

1. **Check existing issues** to avoid duplicates
2. **Test with latest version** to ensure bug still exists
3. **Gather information**:
   - Python version: `python3 --version`
   - OS and version
   - Steps to reproduce
   - Expected vs actual behavior
   - Log files from `logs/` directory

**Submit bug report**:
- Use the bug report template
- Provide clear, descriptive title
- Include all gathered information
- Add relevant logs (redact personal paths)

### Suggesting Features

Before suggesting a feature:

1. **Check existing feature requests**
2. **Consider if it benefits most users**
3. **Think about implementation complexity**

**Submit feature request**:
- Use the feature request template
- Explain the problem it solves
- Provide use cases
- Suggest possible implementation (optional)

### Contributing Code

We welcome code contributions! Areas where help is needed:

#### High Priority
- [ ] Dry-run mode implementation
- [ ] Interactive mode for unknown files
- [ ] Unit tests for core functions
- [ ] Windows native support testing
- [ ] Performance optimization for large libraries

#### Medium Priority
- [ ] Additional music categories (K-Pop, Classical, Jazz, etc.)
- [ ] Album-based organization option
- [ ] CSV export functionality
- [ ] Web UI for configuration
- [ ] Docker containerization

#### Low Priority
- [ ] GUI application
- [ ] Cloud storage integration
- [ ] Machine learning genre detection
- [ ] Real-time folder monitoring

## Getting Started

### Fork and Clone

```bash
# Fork the repository on GitHub

# Clone your fork
git clone https://github.com/YOUR_USERNAME/music-auto-sorter.git
cd music-auto-sorter

# Add upstream remote
git remote add upstream https://github.com/ORIGINAL_OWNER/music-auto-sorter.git
```

### Create a Branch

```bash
# Update main branch
git checkout main
git pull upstream main

# Create feature branch
git checkout -b feature/your-feature-name

# Or bug fix branch
git checkout -b fix/bug-description
```

## Development Setup

### Prerequisites

- Python 3.8 or higher
- pip or pip3
- Git
- Text editor or IDE

### Install Development Dependencies

```bash
# Install mutagen
pip3 install mutagen

# Install development tools (optional)
pip3 install pytest black flake8 mypy
```

### Test Your Setup

```bash
# Run the sorter on test files
mkdir test_music
cp /path/to/test/files/*.mp3 test_music/
python3 music_sorter.py

# Check logs
cat logs/sort_*.log
```

## Coding Standards

### Python Style Guide

Follow [PEP 8](https://pep8.org/) style guide:

```python
# Good
def sort_music_files(directory: Path, config: Dict) -> bool:
    """Sort music files in directory using config.

    Args:
        directory: Path to unsorted music directory
        config: Configuration dictionary with genre mappings

    Returns:
        True if sorting successful, False otherwise
    """
    pass

# Bad
def sortMusicFiles(dir,cfg):
    pass
```

### Code Formatting

Use `black` for automatic formatting:

```bash
# Format a file
black music_sorter.py

# Check without modifying
black --check music_sorter.py
```

### Linting

Use `flake8` for linting:

```bash
flake8 music_sorter.py
```

### Type Hints

Use type hints where appropriate:

```python
from typing import Dict, List, Optional, Tuple
from pathlib import Path

def get_metadata(filepath: Path) -> Tuple[Optional[str], Optional[str]]:
    """Extract genre and artist from file metadata."""
    pass
```

### Docstrings

Use Google-style docstrings:

```python
def categorize_file(filename: str, metadata: Dict) -> str:
    """Categorize music file based on metadata and filename.

    Args:
        filename: Name of the music file
        metadata: Dictionary containing genre, artist, album

    Returns:
        Category name (e.g., 'African', 'Hip-Hop & R&B')

    Raises:
        ValueError: If filename is empty

    Examples:
        >>> categorize_file('wizkid.mp3', {'genre': 'Afrobeats'})
        'African'
    """
    pass
```

## Commit Guidelines

### Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Type**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code formatting (no logic change)
- `refactor`: Code refactoring
- `test`: Adding/updating tests
- `chore`: Maintenance tasks

**Examples**:

```
feat(sorting): add dry-run mode

- Added --dry-run flag to preview operations
- Shows what would happen without moving files
- Helpful for testing configuration changes

Closes #42
```

```
fix(duplicate): improve MD5 hash comparison

Fixed issue where duplicates weren't detected for large files
due to memory constraints. Now uses chunked reading.

Fixes #38
```

```
docs(readme): add troubleshooting section

Added common issues and solutions to README
```

### Commit Best Practices

- **Atomic commits**: One logical change per commit
- **Clear messages**: Explain "why" not just "what"
- **Reference issues**: Use `Fixes #123` or `Closes #456`
- **Sign commits**: Use `git commit -s` for sign-off

## Pull Request Process

### Before Submitting PR

1. **Update your branch**:
   ```bash
   git checkout main
   git pull upstream main
   git checkout your-feature-branch
   git rebase main
   ```

2. **Test thoroughly**:
   - Run on sample music files
   - Check logs for errors
   - Test edge cases

3. **Update documentation**:
   - Update README if needed
   - Update CHANGELOG.md
   - Add code comments

4. **Verify code quality**:
   ```bash
   black music_sorter.py
   flake8 music_sorter.py
   ```

### Submitting PR

1. **Push to your fork**:
   ```bash
   git push origin your-feature-branch
   ```

2. **Create Pull Request** on GitHub:
   - Use PR template
   - Clear, descriptive title
   - Explain what changed and why
   - Reference related issues
   - Add screenshots if UI changes

3. **PR Description Template**:
   ```markdown
   ## Description
   Brief description of changes

   ## Motivation
   Why this change is needed

   ## Changes Made
   - Change 1
   - Change 2
   - Change 3

   ## Testing
   How you tested these changes

   ## Screenshots (if applicable)

   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Self-reviewed code
   - [ ] Commented complex code
   - [ ] Updated documentation
   - [ ] No new warnings
   - [ ] Added tests (if applicable)
   - [ ] All tests pass
   ```

### PR Review Process

1. **Automated checks**: CI/CD runs automatically
2. **Code review**: Maintainer reviews code
3. **Feedback**: Address review comments
4. **Approval**: PR approved by maintainer
5. **Merge**: PR merged to main branch

### After PR Merged

```bash
# Update your fork
git checkout main
git pull upstream main
git push origin main

# Delete feature branch
git branch -d your-feature-branch
git push origin --delete your-feature-branch
```

## Testing

### Manual Testing

Always test your changes:

```bash
# Create test directory
mkdir -p test_music/unsorted
cp /path/to/sample/music/*.mp3 test_music/unsorted/

# Run sorter
python3 music_sorter.py

# Verify results
ls -R test_music/
cat logs/sort_*.log
```

### Test Cases to Cover

- **File formats**: Test MP3, M4A, FLAC, etc.
- **Metadata scenarios**:
  - Files with complete metadata
  - Files with partial metadata
  - Files with no metadata
- **Filename patterns**: Various naming conventions
- **Duplicates**: Same file, different names
- **Junk files**: System files, images
- **Edge cases**:
  - Very long filenames
  - Special characters in names
  - Empty files
  - Corrupted files

### Unit Tests (Future)

```python
# Example test structure
import unittest
from music_sorter import MusicSorter

class TestMusicSorter(unittest.TestCase):
    def test_categorize_by_metadata(self):
        sorter = MusicSorter(...)
        category = sorter.categorize_by_metadata('Afrobeats', 'Wizkid')
        self.assertEqual(category, 'African')

    def test_duplicate_detection(self):
        # Test duplicate file detection
        pass
```

## Documentation

### Code Documentation

- Add docstrings to all functions and classes
- Comment complex logic
- Use type hints
- Keep comments up to date

### User Documentation

Update when adding features:
- **README.md**: User-facing documentation
- **QUICK_START.txt**: Quick reference
- **CHANGELOG.md**: Version history
- **Examples**: Add usage examples

### Configuration Documentation

Document any new config options:

```json
{
  "new_option": {
    "description": "What this option does",
    "type": "string|number|boolean",
    "default": "default value",
    "example": "example value"
  }
}
```

## Questions?

- **General questions**: Open a [Discussion](https://github.com/yourusername/music-auto-sorter/discussions)
- **Bug reports**: Open an [Issue](https://github.com/yourusername/music-auto-sorter/issues)
- **Feature requests**: Open an [Issue](https://github.com/yourusername/music-auto-sorter/issues)

## Recognition

Contributors will be recognized in:
- README.md acknowledgments section
- Release notes
- CHANGELOG.md

Thank you for contributing! 🎵
