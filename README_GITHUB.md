# BT Group Organization Chart Generator

> 🚀 Automatically generate professional PDF organization charts from Google Sheets data

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📋 Features

✅ **Google Sheets Backend** - Easy data entry and updates  
✅ **Professional PDF Output** - High-quality, printable org charts  
✅ **Automatic Hierarchy** - Builds tree structure from manager relationships  
✅ **Status Indicators** - Visual markers for vacant positions and departing employees  
✅ **Department Colors** - Automatic color-coding by department  
✅ **Environment Variables** - Secure configuration with .env support  
✅ **Multiple Page Sizes** - A3/A4 in landscape or portrait  
✅ **Version History** - Timestamped outputs for tracking changes  

## 🎬 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/bt-orgchart-generator.git
cd bt-orgchart-generator
```

### 2. Set Up Python Environment

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your settings
nano .env  # or use your preferred editor
```

**Edit `.env` file:**
```bash
GOOGLE_CREDENTIALS_FILE=credentials.json
GOOGLE_SPREADSHEET_NAME=BT Org Chart Data
GOOGLE_WORKSHEET_NAME=Employees
OUTPUT_DIRECTORY=./outputs
PAGE_SIZE=landscape_a3
```

### 4. Set Up Google Sheets API

**a) Create Google Cloud Project**
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project (e.g., "BT Org Chart")
3. Enable Google Sheets API:
   - Navigate to "APIs & Services" > "Library"
   - Search for "Google Sheets API"
   - Click "Enable"

**b) Create Service Account**
1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "Service Account"
3. Name it (e.g., "orgchart-reader")
4. Click "Create and Continue"
5. Skip optional steps, click "Done"

**c) Download Credentials**
1. Click on the service account you just created
2. Go to "Keys" tab
3. Click "Add Key" > "Create New Key"
4. Choose "JSON" format
5. Download and save as `credentials.json` in project root

**d) Share Your Google Sheet**
1. Copy the service account email from the JSON file
2. Open your Google Sheet
3. Click "Share" and paste the service account email
4. Give "Viewer" access

### 5. Prepare Your Google Sheet

Create a Google Sheet with this structure:

| Employee_ID | Full_Name | Title | Manager_ID | Department | Status | Email | Notes |
|-------------|-----------|-------|------------|------------|--------|-------|-------|
| 1 | Ahmed Talha | Head of Operations | NULL | Management | Active | ahmed@bt.com | |
| 2 | Saleem El-Wazeer | LC DME 1 | 1 | LC | Active | saleem@bt.com | |

See [GOOGLE_SHEETS_TEMPLATE.md](GOOGLE_SHEETS_TEMPLATE.md) for detailed structure.

### 6. Verify Setup

```bash
python verify_setup.py
```

### 7. Generate Your First Org Chart

```bash
python generate_orgchart.py
```

Your PDF will be in the `outputs/` directory! 🎉

## 📚 Usage

### Basic Usage

```bash
# Generate with default settings (from .env)
python generate_orgchart.py
```

### Advanced Usage

```bash
# Override spreadsheet name
python generate_orgchart.py --sheet "My Org Chart"

# Custom output filename
python generate_orgchart.py --output "q4_orgchart.pdf"

# Different page size
python generate_orgchart.py --page landscape_a4

# All together
python generate_orgchart.py \
  --sheet "BT Org Chart Data" \
  --worksheet "Employees" \
  --output "orgchart_final.pdf" \
  --page landscape_a3
```

### Environment Variables

Configure these in your `.env` file:

| Variable | Description | Default |
|----------|-------------|---------|
| `GOOGLE_CREDENTIALS_FILE` | Path to Google service account JSON | `credentials.json` |
| `GOOGLE_SPREADSHEET_NAME` | Name of your Google Spreadsheet | `BT Org Chart Data` |
| `GOOGLE_WORKSHEET_NAME` | Name of the worksheet | `Employees` |
| `OUTPUT_DIRECTORY` | Where to save PDFs | `./outputs` |
| `OUTPUT_FILENAME_PREFIX` | Prefix for generated files | `orgchart` |
| `PAGE_SIZE` | Default page size | `landscape_a3` |

**Custom Department Colors** (optional):
```bash
COLOR_MANAGEMENT=#2E5090
COLOR_LC=#4A7BA7
COLOR_FAS=#6B8E23
```

## 📁 Project Structure

```
bt-orgchart-generator/
├── .env                      # Your configuration (create from .env.example)
├── .env.example              # Example environment variables
├── .gitignore                # Git ignore rules
├── credentials.json          # Google API credentials (you provide)
├── requirements.txt          # Python dependencies
│
├── config.py                 # Configuration loader
├── generate_orgchart.py      # Main script
├── google_sheets_reader.py   # Google Sheets integration
├── chart_builder.py          # Hierarchy builder
├── pdf_exporter.py           # PDF generation
├── verify_setup.py           # Setup verification
│
├── outputs/                  # Generated PDFs (created automatically)
│
├── README.md                 # This file
├── QUICKSTART.md             # Quick start guide
├── GOOGLE_SHEETS_TEMPLATE.md # Sheet structure guide
└── PROJECT_SUMMARY.md        # Technical overview
```

## 🔄 Updating Your Org Chart

1. **Edit Google Sheet** - Update employee data
2. **Regenerate PDF**:
   ```bash
   python generate_orgchart.py
   ```
3. **Done!** - New PDF in outputs directory

**Update time: Under 2 minutes from edit to PDF**

## 🎨 Features Explained

### Status Indicators

- **Active** (default): Solid colored box with white text
- **Vacant**: White box with dashed border, "VACANT" label
- **Leaving**: Normal box with "LEAVING" label

### Department Colors

Boxes are automatically colored by department (customizable in `.env`):
- Management: Dark Blue (#2E5090)
- LC: Medium Blue (#4A7BA7)
- FAS: Olive Green (#6B8E23)
- Engineering: Slate Blue (#483D8B)

### Page Sizes

- `landscape_a3` - Best for large organizations (default)
- `landscape_a4` - More compact, fits on standard paper
- `portrait_a3` - Vertical orientation, tall hierarchies
- `portrait_a4` - Smallest, for simple structures

## 🔧 Development

### Running Tests

```bash
# Verify setup
python verify_setup.py

# Test with sample data
python chart_builder.py
python pdf_exporter.py
```

### Making Changes

1. Create a feature branch
   ```bash
   git checkout -b feature/my-new-feature
   ```

2. Make your changes

3. Test thoroughly
   ```bash
   python verify_setup.py
   python generate_orgchart.py
   ```

4. Commit and push
   ```bash
   git add .
   git commit -m "Add my new feature"
   git push origin feature/my-new-feature
   ```

## 🐛 Troubleshooting

### "Credentials file not found"

**Problem**: `credentials.json` is missing  
**Solution**: Download from Google Cloud Console (see Setup step 4c)

### "Spreadsheet not found"

**Problem**: Can't access your Google Sheet  
**Solution**: 
1. Verify sheet name in `.env` matches exactly (case-sensitive)
2. Ensure sheet is shared with service account email
3. Service account needs "Viewer" access

### "Module 'dotenv' not found"

**Problem**: Dependencies not installed  
**Solution**: 
```bash
pip install -r requirements.txt
```

### "Permission denied" on outputs folder

**Problem**: Can't write to outputs directory  
**Solution**: 
```bash
mkdir outputs
chmod 755 outputs
```

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes with tests
4. Submit a pull request

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: See [QUICKSTART.md](QUICKSTART.md) for quick reference
- **Template Help**: See [GOOGLE_SHEETS_TEMPLATE.md](GOOGLE_SHEETS_TEMPLATE.md)
- **Issues**: Open an issue on GitHub
- **Setup Verification**: Run `python verify_setup.py`

## 🚀 Roadmap

### Phase 2 (Planned)
- [ ] VSD/Visio export
- [ ] Employee photos in boxes
- [ ] Filter by department
- [ ] Multiple chart templates
- [ ] Excel/CSV import

### Phase 3 (Future)
- [ ] Desktop GUI
- [ ] Version comparison
- [ ] Automated email reports
- [ ] SharePoint integration

## 📊 Project Statistics

- **Language**: Python 3.7+
- **Lines of Code**: ~1,500
- **Setup Time**: 15-20 minutes (one time)
- **Generation Time**: 5-10 seconds
- **Supported Formats**: PDF (VSD coming soon)

---

**Version**: 1.0  
**Author**: Mohamed, BT Applied Technology  
**Updated**: November 2024  

⭐ Star this repo if you find it useful!
