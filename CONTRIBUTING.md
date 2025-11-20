# Contributing to BT Org Chart Generator

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- Git
- Google Cloud account (for testing)
- Basic knowledge of Python and Git

### Setting Up Development Environment

1. **Fork the repository**
   ```bash
   # Click "Fork" on GitHub, then clone your fork
   git clone https://github.com/YOUR_USERNAME/bt-orgchart-generator.git
   cd bt-orgchart-generator
   ```

2. **Set up the development environment**
   ```bash
   # On Unix/Linux/macOS
   ./setup.sh
   
   # On Windows
   setup.bat
   ```

3. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

## 📝 Development Guidelines

### Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and small
- Use type hints where appropriate

**Example:**
```python
def calculate_position(employee: Employee, level: int) -> tuple[float, float]:
    """
    Calculate the x, y position for an employee box
    
    Args:
        employee: Employee object to position
        level: Hierarchy level (0 = top)
    
    Returns:
        Tuple of (x, y) coordinates in points
    """
    # Implementation here
```

### Commit Messages

Use clear, descriptive commit messages:

```bash
# Good
git commit -m "Add support for custom department colors in PDF export"
git commit -m "Fix: Handle empty Manager_ID in Google Sheets"
git commit -m "Docs: Update setup instructions for Windows"

# Bad
git commit -m "fixed stuff"
git commit -m "updates"
```

**Format:**
- Start with a verb (Add, Fix, Update, Remove, Refactor)
- Keep first line under 50 characters
- Add detailed description if needed

### Testing

Before submitting a PR:

1. **Verify setup works**
   ```bash
   python verify_setup.py
   ```

2. **Test with sample data**
   ```bash
   python generate_orgchart.py
   ```

3. **Check for errors**
   - Test with missing credentials
   - Test with invalid Google Sheet
   - Test with malformed data

4. **Test your specific changes**
   - Add test cases if adding new features
   - Ensure existing functionality still works

## 🐛 Reporting Bugs

### Before Submitting a Bug Report

- Check if the bug has already been reported in Issues
- Ensure you're using the latest version
- Run `python verify_setup.py` to check configuration

### Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Run command '...'
2. See error '...'

**Expected behavior**
What you expected to happen.

**Environment:**
 - OS: [e.g., Windows 10, macOS 13, Ubuntu 22.04]
 - Python Version: [e.g., 3.9.5]
 - Project Version/Commit: [e.g., v1.0 or commit hash]

**Additional context**
Error messages, screenshots, or any other context.
```

## ✨ Suggesting Features

We welcome feature suggestions! Please:

1. Check if the feature has been suggested already
2. Provide a clear use case
3. Describe the expected behavior
4. Consider implementation complexity

**Feature Request Template:**
```markdown
**Feature Description**
Clear description of the feature.

**Use Case**
Why would this be useful? Who would benefit?

**Proposed Solution**
How do you envision this working?

**Alternatives Considered**
Any alternative solutions you've thought about?
```

## 🔧 Pull Request Process

### Before Submitting

- [ ] Code follows style guidelines
- [ ] Docstrings added for new functions
- [ ] Tested with sample data
- [ ] Updated documentation if needed
- [ ] Commit messages are clear
- [ ] Branch is up to date with main

### Submitting PR

1. **Push your changes**
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create Pull Request on GitHub**
   - Provide a clear title
   - Describe what changed and why
   - Reference any related issues

3. **PR Description Template**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation update
   - [ ] Code refactoring
   
   ## Testing
   How was this tested?
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Self-review completed
   - [ ] Documentation updated
   - [ ] No new warnings generated
   ```

### Review Process

- Maintainers will review your PR
- Address any requested changes
- Once approved, it will be merged

## 📚 Areas for Contribution

### High Priority

- VSD/Visio export functionality
- Unit tests for core modules
- Employee photo support
- Filter/department views

### Medium Priority

- GUI interface
- Excel/CSV import
- Multiple chart templates
- Version comparison

### Documentation

- More examples
- Video tutorials
- Troubleshooting guides
- Translation to other languages

### Good First Issues

Look for issues labeled `good first issue` - these are perfect for new contributors!

## 🎯 Code Areas

### Core Modules

1. **google_sheets_reader.py**
   - Google Sheets integration
   - Data validation
   - Error handling

2. **chart_builder.py**
   - Hierarchy construction
   - Data structure optimization
   - Position calculation

3. **pdf_exporter.py**
   - PDF rendering
   - Layout algorithms
   - Styling and colors

4. **config.py**
   - Configuration management
   - Environment variables
   - Validation

### Future Modules (PRs Welcome!)

- `vsd_exporter.py` - Visio export
- `excel_importer.py` - Excel data import
- `photo_handler.py` - Employee photo management
- `template_manager.py` - Multiple chart templates

## 💡 Development Tips

### Testing Google Sheets Integration

Create a test spreadsheet with sample data:
```
1 | Test User 1 | CEO        | NULL | Management | Active
2 | Test User 2 | VP Sales   | 1    | Sales      | Active
3 | Test User 3 | Manager    | 2    | Sales      | Vacant
```

### Debugging

Use Python's logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Common Issues

1. **ImportError**: Make sure virtual environment is activated
2. **Authentication Error**: Check credentials.json is valid
3. **Layout Issues**: Test with different org sizes

## 📞 Getting Help

- **Questions**: Open a Discussion on GitHub
- **Bugs**: Open an Issue with bug template
- **Feature Ideas**: Open an Issue with feature template
- **Chat**: Join our Discord/Slack (if applicable)

## 🙏 Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Given credit in code comments

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing!** 🎉

Your efforts help make this tool better for everyone.
