# Contributing to Task Manager

Thank you for your interest in contributing! This is a great learning project for entry-level developers.

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. If not, create a new issue with:
   - Clear title describing the bug
   - Steps to reproduce
   - Expected vs. actual behavior
   - Your environment (Python version, OS, etc.)

### Suggesting Enhancements

1. Check the Issues page for existing suggestions
2. Create a new issue with:
   - Clear title
   - Detailed description of the enhancement
   - Examples of how it would work
   - Why it would be useful

### Submitting Changes

1. Fork the repository
2. Create a new branch: `git checkout -b feature/your-feature-name`
3. Make your changes
4. Write or update tests for your changes
5. Run tests: `python -m pytest tests/`
6. Commit with clear message: `git commit -am 'Add some feature'`
7. Push to your branch: `git push origin feature/your-feature-name`
8. Submit a Pull Request

## Development Setup

```bash
# Clone the repo
git clone https://github.com/libaoallenglenn-pixel/README.md-Allen-Glenn-Libao.git
cd README.md-Allen-Glenn-Libao

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions small and focused

## Testing

All new features should include tests:

```bash
python -m pytest tests/
python -m pytest tests/ --cov=  # With coverage report
```

## Questions?

Feel free to open an issue with the question label!
