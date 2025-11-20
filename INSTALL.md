# Installation Guide

Complete installation instructions for BT Org Chart Generator.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Quick Install](#quick-install)
- [Manual Install](#manual-install)
- [Google Sheets Setup](#google-sheets-setup)
- [Configuration](#configuration)
- [Verification](#verification)
- [Troubleshooting](#troubleshooting)

## Prerequisites

### Required

- **Python 3.7 or higher**
  - Check: `python --version` or `python3 --version`
  - Download: [python.org/downloads](https://www.python.org/downloads/)

- **pip** (Python package manager)
  - Usually included with Python
  - Check: `pip --version`

- **Git** (for cloning repository)
  - Check: `git --version`
  - Download: [git-scm.com](https://git-scm.com/)

### Recommended

- **Virtual environment tool** (venv, virtualenv, or conda)
- **Google Cloud account** (free tier works)
- **Text editor** or IDE (VS Code, PyCharm, etc.)

## Quick Install

### Option 1: Automated Setup (Recommended)

#### Linux / macOS

```bash
# Clone repository
git clone https://github.com/yourusername/bt-orgchart-generator.git
cd bt-orgchart-generator

# Run setup script
chmod +x setup.sh
./setup.sh

# Follow prompts
```

#### Windows

```bash
# Clone repository
git clone https://github.com/yourusername/bt-orgchart-generator.git
cd bt-orgchart-generator

# Run setup script
setup.bat

# Follow prompts
```

The setup script will:
1. ✅ Check Python version
2. ✅ Create virtual environment
3. ✅ Install dependencies
4. ✅ Create .env file
5. ✅ Create outputs directory
6. ✅ Verify setup

## Manual Install

### Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/bt-orgchart-generator.git
cd bt-orgchart-generator
```

### Step 2: Create Virtual Environment

#### Using venv (recommended)

```bash
# Create
python -m venv venv

# Activate
source venv/bin/activate          # Linux/Mac
venv\Scripts\activate             # Windows
```

#### Using conda

```bash
# Create
conda create -n orgchart python=3.9

# Activate
conda activate orgchart
```

### Step 3: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt
```

**Packages installed:**
- `gspread` (6.0.0) - Google Sheets API
- `google-auth` (2.23.4) - Authentication
- `google-auth-oauthlib` (1.1.0) - OAuth support
- `reportlab` (4.0.7) - PDF generation
- `Pillow` (10.1.0) - Image processing
- `python-dotenv` (1.0.0) - Environment variables

### Step 4: Configure Environment

```bash
# Copy template
cp .env.example .env

# Edit with your settings
nano .env  # or use your preferred editor
```

**Required settings:**
```env
GOOGLE_CREDENTIALS_FILE=credentials.json
GOOGLE_SPREADSHEET_NAME=BT Org Chart Data
GOOGLE_WORKSHEET_NAME=Employees
```

### Step 5: Create Directories

```bash
mkdir -p outputs
```

## Google Sheets Setup

### Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Click "Select a project" → "New Project"
3. Enter project name (e.g., "BT Org Chart")
4. Click "Create"

### Step 2: Enable Google Sheets API

1. In Cloud Console, go to "APIs & Services" → "Library"
2. Search for "Google Sheets API"
3. Click on it
4. Click "Enable"

### Step 3: Create Service Account

1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "Service Account"
3. Enter name: `orgchart-reader`
4. Click "Create and Continue"
5. Skip optional steps
6. Click "Done"

### Step 4: Generate Credentials

1. Click on the service account you just created
2. Go to "Keys" tab
3. Click "Add Key" → "Create New Key"
4. Choose format: **JSON**
5. Click "Create"
6. File downloads automatically

### Step 5: Save Credentials

```bash
# Move downloaded file to project directory
mv ~/Downloads/your-project-*.json credentials.json
```

**Important:** The credentials.json file should be in your project root directory.

### Step 6: Get Service Account Email

From the credentials.json file or Cloud Console, copy the service account email:

```
orgchart-reader@your-project-id.iam.gserviceaccount.com
```

### Step 7: Prepare Google Sheet

1. Create a new Google Sheet
2. Name it: `BT Org Chart Data`
3. Create worksheet: `Employees`
4. Add column headers:
   ```
   Employee_ID | Full_Name | Title | Manager_ID | Department | Status | Email | Notes
   ```
5. Add your employee data

See [docs/GOOGLE_SHEETS_TEMPLATE.md](docs/GOOGLE_SHEETS_TEMPLATE.md) for details.

### Step 8: Share Sheet

1. Click "Share" button in Google Sheet
2. Paste service account email
3. Set permissions: **Viewer**
4. Uncheck "Notify people"
5. Click "Share" or "Done"

## Configuration

### Environment Variables

Edit `.env` file:

```env
# Google Sheets Configuration
GOOGLE_CREDENTIALS_FILE=credentials.json
GOOGLE_SPREADSHEET_NAME=BT Org Chart Data
GOOGLE_WORKSHEET_NAME=Employees

# Output Configuration
OUTPUT_FILENAME_PREFIX=orgchart
DEFAULT_PAGE_SIZE=landscape_a3
OUTPUT_DIRECTORY=outputs

# Organization
ORGANIZATION_NAME=BT GROUP - Projects Delivery
```

### Configuration Options

| Variable | Default | Description |
|----------|---------|-------------|
| `GOOGLE_CREDENTIALS_FILE` | `credentials.json` | Path to credentials |
| `GOOGLE_SPREADSHEET_NAME` | `BT Org Chart Data` | Sheet name |
| `GOOGLE_WORKSHEET_NAME` | `Employees` | Worksheet name |
| `OUTPUT_FILENAME_PREFIX` | `orgchart` | Filename prefix |
| `DEFAULT_PAGE_SIZE` | `landscape_a3` | Default page size |
| `OUTPUT_DIRECTORY` | `outputs` | Output directory |
| `ORGANIZATION_NAME` | `BT GROUP - Projects Delivery` | Org name in header |

## Verification

### Step 1: Verify Setup

```bash
python verify_setup.py
```

This checks:
- ✅ Python version
- ✅ Dependencies installed
- ✅ Project files present
- ✅ Credentials file exists
- ✅ Google Sheets connection

### Step 2: Test Generation

```bash
python generate_orgchart.py
```

Expected output:
```
==================================================
  BT GROUP - Organization Chart Generator
==================================================

Step 1: Connecting to Google Sheets
--------------------------------------
✓ Successfully authenticated with Google Sheets
✓ Opened spreadsheet: 'BT Org Chart Data'
✓ Retrieved 25 employee records

Step 2: Building Organization Hierarchy
--------------------------------------
✓ Built hierarchy: 25 employees, 1 top-level, max depth: 4

Step 3: Generating PDF
--------------------------------------
✓ PDF generated successfully: outputs/orgchart_2024-11-20.pdf

==================================================
✓ SUCCESS!
==================================================
```

## Troubleshooting

### Python Not Found

**Problem:** `python: command not found`

**Solution:**
```bash
# Try python3
python3 --version

# Or install Python
# Ubuntu/Debian
sudo apt-get install python3 python3-pip

# macOS
brew install python3

# Windows
# Download from python.org
```

### pip Install Fails

**Problem:** Permission denied or SSL errors

**Solution:**
```bash
# Use --user flag
pip install --user -r requirements.txt

# Or upgrade pip
python -m pip install --upgrade pip

# For SSL issues
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### Credentials Not Found

**Problem:** `credentials.json not found`

**Solution:**
1. Verify file is in project root
2. Check filename is exactly `credentials.json`
3. Re-download from Google Cloud Console if needed

```bash
# Check if file exists
ls -la credentials.json

# Verify JSON is valid
python -c "import json; json.load(open('credentials.json'))"
```

### Google Sheets Access Denied

**Problem:** Cannot access spreadsheet

**Solution:**
1. Verify sheet is shared with service account email
2. Check sheet name matches exactly (case-sensitive)
3. Ensure API is enabled in Cloud Console

```bash
# Test authentication
python -c "from google_sheets_reader import GoogleSheetsReader; \
           r = GoogleSheetsReader('credentials.json', 'BT Org Chart Data'); \
           r.authenticate()"
```

### Module Import Errors

**Problem:** `ModuleNotFoundError`

**Solution:**
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Check virtual environment is activated
which python  # Should show venv path

# Activate if needed
source venv/bin/activate
```

### Permission Errors (Windows)

**Problem:** Cannot run scripts

**Solution:**
```powershell
# Run as administrator or
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Uninstall

### Remove Virtual Environment

```bash
# Deactivate
deactivate

# Remove directory
rm -rf venv/
```

### Remove Application

```bash
# Delete project directory
cd ..
rm -rf bt-orgchart-generator/
```

## Next Steps

After successful installation:

1. **Read documentation**: [docs/QUICKSTART.md](docs/QUICKSTART.md)
2. **Configure settings**: Edit `.env` file
3. **Prepare data**: Set up Google Sheet
4. **Generate chart**: Run `python generate_orgchart.py`

## Getting Help

- 📖 [Documentation](docs/)
- 🐛 [Issue Tracker](https://github.com/yourusername/bt-orgchart-generator/issues)
- 💬 [Discussions](https://github.com/yourusername/bt-orgchart-generator/discussions)

## System Requirements

### Minimum

- Python 3.7+
- 50 MB disk space
- 512 MB RAM
- Internet connection (for Google Sheets API)

### Recommended

- Python 3.9+
- 100 MB disk space
- 1 GB RAM
- Stable internet connection
- SSD for faster PDF generation

## Supported Platforms

- ✅ Linux (Ubuntu 18.04+, Debian 10+, CentOS 7+)
- ✅ macOS (10.14+)
- ✅ Windows (10+, Server 2016+)
- ✅ WSL (Windows Subsystem for Linux)

---

**Installation complete!** Ready to generate org charts. 🎉
