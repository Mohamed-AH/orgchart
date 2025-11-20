# GitHub Migration Guide

Complete guide for making the BT Org Chart Generator GitHub-ready.

## 🎯 What Changed

The project has been transformed into a GitHub-friendly, production-ready repository with:

- ✅ Environment variable configuration (.env)
- ✅ Proper .gitignore for security
- ✅ Automated setup scripts
- ✅ GitHub Actions CI/CD
- ✅ Comprehensive documentation
- ✅ Contributing guidelines
- ✅ MIT License
- ✅ Proper project structure

## 📦 New Files Added

### Configuration & Security

| File | Purpose |
|------|---------|
| `.env.example` | Environment variable template |
| `.gitignore` | Prevents committing sensitive files |
| `config.py` | Centralized configuration management |
| `credentials.json.example` | Credentials file template |

### Setup & Automation

| File | Purpose |
|------|---------|
| `setup.sh` | Linux/Mac automated setup |
| `setup.bat` | Windows automated setup |
| `verify_setup.py` | Setup verification tool (updated) |

### Documentation

| File | Purpose |
|------|---------|
| `README_GITHUB.md` | GitHub-optimized README with badges |
| `INSTALL.md` | Comprehensive installation guide |
| `CONTRIBUTING.md` | Contribution guidelines |
| `CHANGELOG.md` | Version history |
| `LICENSE` | MIT License |
| `docs/` | Documentation directory |

### CI/CD

| File | Purpose |
|------|---------|
| `.github/workflows/ci.yml` | GitHub Actions workflow |

## 🔒 Security Improvements

### Before (Not Secure)
```python
credentials_file = "credentials.json"  # Hardcoded
spreadsheet_name = "BT Org Chart Data"  # Hardcoded
```

### After (Secure)
```python
from config import config

credentials_file = config.GOOGLE_CREDENTIALS_FILE  # From .env
spreadsheet_name = config.GOOGLE_SPREADSHEET_NAME  # From .env
```

### What's Protected

The `.gitignore` file prevents these from being committed:

```gitignore
# Credentials and Secrets
credentials.json
.env
*.env

# Output Files
*.pdf
outputs/*.pdf

# Python cache
__pycache__/
*.pyc

# Virtual environments
venv/
env/
```

## ⚙️ Configuration System

### Old Way (Hardcoded)

```python
def generate_orgchart(
    credentials_file="credentials.json",
    spreadsheet_name="BT Org Chart Data"
):
    # Fixed values
```

### New Way (Environment Variables)

**1. Create .env file:**
```env
GOOGLE_CREDENTIALS_FILE=credentials.json
GOOGLE_SPREADSHEET_NAME=BT Org Chart Data
GOOGLE_WORKSHEET_NAME=Employees
OUTPUT_DIRECTORY=outputs
DEFAULT_PAGE_SIZE=landscape_a3
ORGANIZATION_NAME=BT GROUP - Projects Delivery
```

**2. Load automatically:**
```python
from config import config

# Values loaded from .env
credentials = config.GOOGLE_CREDENTIALS_FILE
sheet_name = config.GOOGLE_SPREADSHEET_NAME
```

**3. Override via command line:**
```bash
python generate_orgchart.py --sheet "Different Sheet"
```

## 📁 New Project Structure

```
bt-orgchart-generator/
│
├── .env                          # Configuration (create from .env.example)
├── .env.example                  # Template
├── .gitignore                    # Git ignore rules
├── LICENSE                       # MIT License
├── README.md                     # Original README
├── README_GITHUB.md              # GitHub-optimized README
├── INSTALL.md                    # Installation guide
├── CONTRIBUTING.md               # Contribution guide
├── CHANGELOG.md                  # Version history
├── requirements.txt              # Python dependencies (updated)
│
├── setup.sh                      # Linux/Mac setup
├── setup.bat                     # Windows setup
│
├── config.py                     # Configuration loader (NEW)
├── generate_orgchart.py          # Main script (updated)
├── google_sheets_reader.py       # Google Sheets API
├── chart_builder.py              # Hierarchy builder
├── pdf_exporter.py               # PDF generator (updated)
├── verify_setup.py               # Setup verification (updated)
│
├── credentials.json              # Your credentials (NOT in git)
├── credentials.json.example      # Template
│
├── outputs/                      # Generated PDFs (NOT in git)
│   └── .gitkeep
│
├── docs/                         # Documentation
│   ├── QUICKSTART.md
│   ├── GOOGLE_SHEETS_TEMPLATE.md
│   ├── PROJECT_SUMMARY.md
│   └── INDEX.md
│
└── .github/
    └── workflows/
        └── ci.yml                # GitHub Actions
```

## 🚀 Setup Process Comparison

### Before (Manual)

```bash
# 1. Install dependencies
pip install gspread google-auth reportlab

# 2. Create credentials.json manually

# 3. Edit Python files with hardcoded values

# 4. Run script
python generate_orgchart.py
```

### After (Automated)

```bash
# 1. Run setup script
./setup.sh  # or setup.bat on Windows

# 2. Edit .env file
nano .env

# 3. Run script
python generate_orgchart.py

# Everything else is automated!
```

## 🔄 Migration Steps

If you have an existing clone, follow these steps:

### Step 1: Update Files

```bash
# Pull latest changes
git pull origin main

# Install new dependency
pip install python-dotenv
```

### Step 2: Create .env File

```bash
# Copy template
cp .env.example .env

# Edit with your settings
nano .env
```

### Step 3: Update Configuration

**Your old credentials.json stays the same!**

Just make sure .env points to it:
```env
GOOGLE_CREDENTIALS_FILE=credentials.json
```

### Step 4: Verify

```bash
python verify_setup.py
```

### Step 5: Test

```bash
python generate_orgchart.py
```

## 📝 Updated Requirements

The `requirements.txt` now includes:

```txt
gspread==6.0.0
google-auth==2.23.4
google-auth-oauthlib==1.1.0
reportlab==4.0.7
Pillow==10.1.0
python-dotenv==1.0.0  # NEW
```

Install with:
```bash
pip install -r requirements.txt
```

## 🤝 Contributing Workflow

### For Developers

1. **Fork** the repository on GitHub
2. **Clone** your fork:
   ```bash
   git clone https://github.com/yourusername/bt-orgchart-generator.git
   ```
3. **Create branch**:
   ```bash
   git checkout -b feature/my-feature
   ```
4. **Make changes**
5. **Test locally**:
   ```bash
   python verify_setup.py
   python generate_orgchart.py
   ```
6. **Commit**:
   ```bash
   git commit -m "feat: add my feature"
   ```
7. **Push**:
   ```bash
   git push origin feature/my-feature
   ```
8. **Open Pull Request** on GitHub

### For Users

1. **Clone** the repository
2. **Run setup**:
   ```bash
   ./setup.sh  # or setup.bat
   ```
3. **Configure** .env file
4. **Use** the tool:
   ```bash
   python generate_orgchart.py
   ```

## 🔐 Security Best Practices

### DO ✅

- Keep credentials.json in .gitignore
- Use .env for configuration
- Share .env.example (template)
- Never commit API keys
- Use environment variables

### DON'T ❌

- Commit credentials.json
- Hardcode secrets in code
- Share credentials publicly
- Commit .env file
- Store passwords in code

## 🎨 GitHub Features

### Badges (in README_GITHUB.md)

```markdown
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)]
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)]
```

### Issue Templates

Create `.github/ISSUE_TEMPLATE/` with:
- `bug_report.md`
- `feature_request.md`

### Pull Request Template

Create `.github/PULL_REQUEST_TEMPLATE.md`

### GitHub Actions

Automatically runs on push/PR:
- Linting (flake8)
- Formatting check (black)
- Import tests
- Security audit

## 📊 Comparison Summary

| Aspect | Before | After |
|--------|--------|-------|
| Configuration | Hardcoded | Environment variables |
| Setup | Manual (30+ min) | Automated (< 5 min) |
| Security | Exposed secrets | .gitignore protection |
| Documentation | Basic | Comprehensive |
| CI/CD | None | GitHub Actions |
| Contribution | No guide | CONTRIBUTING.md |
| License | Unclear | MIT License |
| Versioning | None | CHANGELOG.md |

## 🎯 Benefits

### For Users
- ✅ Faster setup (automated scripts)
- ✅ Easier configuration (.env file)
- ✅ Better documentation
- ✅ Verified security

### For Developers
- ✅ Clear contribution guidelines
- ✅ Automated testing (CI)
- ✅ Code standards (Black, flake8)
- ✅ Issue templates

### For Organization
- ✅ No exposed credentials
- ✅ Consistent setup process
- ✅ Version control
- ✅ Professional appearance

## 🚦 Quick Commands

```bash
# Setup (first time)
./setup.sh

# Verify configuration
python verify_setup.py

# Generate chart
python generate_orgchart.py

# With options
python generate_orgchart.py --sheet "My Sheet" --output custom.pdf

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Run tests
flake8 .
black --check .
```

## 📚 Documentation Index

| Document | Purpose |
|----------|---------|
| [README_GITHUB.md](README_GITHUB.md) | Main project README |
| [INSTALL.md](INSTALL.md) | Installation guide |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute |
| [CHANGELOG.md](CHANGELOG.md) | Version history |
| [docs/QUICKSTART.md](docs/QUICKSTART.md) | Quick start guide |
| [docs/GOOGLE_SHEETS_TEMPLATE.md](docs/GOOGLE_SHEETS_TEMPLATE.md) | Sheet structure |

## ✅ Checklist for GitHub

Before pushing to GitHub:

- [ ] `.env` is in `.gitignore`
- [ ] `credentials.json` is in `.gitignore`
- [ ] `.env.example` exists with template
- [ ] README updated
- [ ] LICENSE file included
- [ ] Contributing guide added
- [ ] No hardcoded secrets in code
- [ ] Setup scripts tested
- [ ] Documentation complete
- [ ] Virtual environment excluded

## 🎉 Ready to Push

```bash
# Initialize git (if not already)
git init

# Add files
git add .

# Commit
git commit -m "Initial commit: GitHub-ready org chart generator"

# Add remote
git remote add origin https://github.com/yourusername/bt-orgchart-generator.git

# Push
git push -u origin main
```

---

**Your project is now GitHub-ready! 🚀**

Users can clone, setup, and use in under 20 minutes with zero security risks.
