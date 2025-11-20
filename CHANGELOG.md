# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- VSD/VSDX export (Visio format)
- Employee photos in org chart boxes
- Department filtering
- Multiple chart styles
- Desktop GUI application
- Version comparison tool

## [1.0.0] - 2024-11-20

### Added
- Initial release
- Google Sheets integration for employee data
- Automatic hierarchy building from manager relationships
- Professional PDF generation with ReportLab
- Department-based color coding
- Status indicators (Active, Vacant, Leaving)
- Multiple page size options (A3/A4, landscape/portrait)
- Environment variable configuration (.env)
- Automated setup scripts (setup.sh, setup.bat)
- Setup verification tool (verify_setup.py)
- Comprehensive documentation
- MIT License

### Features
- Command-line interface with argparse
- Google Sheets API authentication
- Hierarchical organization structure builder
- PDF export with custom styling
- Configurable page layouts
- Timestamped output files
- Error handling and validation

### Documentation
- README with quick start guide
- Google Sheets template documentation
- Configuration guide
- Troubleshooting guide
- Contributing guidelines
- Project summary

### Development
- Python 3.7+ compatibility
- Virtual environment support
- Requirements.txt for dependencies
- .gitignore for security
- Code formatting standards
- GitHub Actions CI/CD workflow

## [0.1.0] - 2024-11-15 (Internal Beta)

### Added
- Proof of concept implementation
- Basic PDF generation
- Google Sheets reading capability
- Simple hierarchy builder

---

## Release Notes

### Version 1.0.0 - Initial Public Release

This is the first stable release of the BT Org Chart Generator. The tool provides a complete solution for generating professional organization charts from Google Sheets data.

**Key Highlights:**
- ✅ Production-ready code
- ✅ Comprehensive documentation
- ✅ Easy setup process (< 20 minutes)
- ✅ Fast generation (< 10 seconds)
- ✅ Secure credential management
- ✅ Cross-platform support

**What's Working:**
- Google Sheets integration ✅
- PDF generation ✅
- Hierarchy building ✅
- Status indicators ✅
- Department colors ✅
- Multiple page sizes ✅

**Known Limitations:**
- No VSD/Visio export yet
- No employee photos
- No GUI (CLI only)
- No version comparison

**Upgrade Notes:**
This is the first release, no upgrades necessary.

**Breaking Changes:**
None (initial release)

---

## How to Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:
- Reporting bugs
- Suggesting features
- Submitting pull requests
- Code standards

## Support

- 📖 [Documentation](docs/)
- 🐛 [Issue Tracker](https://github.com/yourusername/bt-orgchart-generator/issues)
- 💬 [Discussions](https://github.com/yourusername/bt-orgchart-generator/discussions)

---

[Unreleased]: https://github.com/yourusername/bt-orgchart-generator/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/yourusername/bt-orgchart-generator/releases/tag/v1.0.0
[0.1.0]: https://github.com/yourusername/bt-orgchart-generator/releases/tag/v0.1.0
