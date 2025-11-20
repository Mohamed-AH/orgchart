#!/bin/bash

# BT Org Chart Generator - Setup Script for Unix/Linux/macOS

set -e  # Exit on error

echo "========================================="
echo "  BT Org Chart Generator Setup"
echo "========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Found Python $python_version"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo "✓ pip upgraded"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Copy .env.example if .env doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file with your settings"
else
    echo "✓ .env file already exists"
fi
echo ""

# Create outputs directory
if [ ! -d "outputs" ]; then
    echo "Creating outputs directory..."
    mkdir outputs
    echo "✓ outputs directory created"
else
    echo "✓ outputs directory already exists"
fi
echo ""

# Check for credentials
if [ ! -f "credentials.json" ]; then
    echo "⚠️  WARNING: credentials.json not found"
    echo ""
    echo "Next steps:"
    echo "1. Go to: https://console.cloud.google.com"
    echo "2. Create/select a project"
    echo "3. Enable Google Sheets API"
    echo "4. Create Service Account credentials"
    echo "5. Download JSON and save as 'credentials.json'"
    echo "6. Share your Google Sheet with the service account email"
    echo ""
else
    echo "✓ credentials.json found"
    echo ""
fi

echo "========================================="
echo "  Setup Complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Edit .env with your spreadsheet name"
echo "2. Get credentials.json from Google Cloud Console (if not done)"
echo "3. Run: python verify_setup.py"
echo "4. Run: python generate_orgchart.py"
echo ""
echo "To activate the virtual environment in future:"
echo "  source venv/bin/activate"
echo ""
