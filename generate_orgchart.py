#!/usr/bin/env python3
"""
BT Group Organization Chart Generator
Generates PDF org charts from Google Sheets data

Usage:
    python generate_orgchart.py
    python generate_orgchart.py --sheet "My Org Chart" --output custom_name.pdf
"""

import argparse
from datetime import datetime
import sys
import os

from google_sheets_reader import GoogleSheetsReader
from chart_builder import OrgChartBuilder
from pdf_exporter import PDFOrgChartExporter
from config import Config


def print_banner():
    """Print application banner"""
    print("=" * 70)
    print("  BT GROUP - Organization Chart Generator")
    print("  Generate PDF org charts from Google Sheets data")
    print("=" * 70)
    print()


def validate_config(credentials_file, spreadsheet_name):
    """Validate configuration before starting"""
    
    if not os.path.exists(credentials_file):
        print(f"✗ Error: Credentials file not found: {credentials_file}")
        print()
        print("Setup Instructions:")
        print("1. Go to Google Cloud Console (console.cloud.google.com)")
        print("2. Create a new project or select existing")
        print("3. Enable Google Sheets API")
        print("4. Create Service Account credentials")
        print("5. Download JSON and save as 'credentials.json'")
        print("6. Share your Google Sheet with the service account email")
        print()
        return False
    
    return True


def generate_orgchart(credentials_file=None,
                     spreadsheet_name=None,
                     worksheet_name=None,
                     output_filename=None,
                     page_size=None):
    """
    Main function to generate org chart
    
    Args:
        credentials_file: Path to Google service account JSON (defaults to config)
        spreadsheet_name: Name of Google Spreadsheet (defaults to config)
        worksheet_name: Name of worksheet containing employee data (defaults to config)
        output_filename: Name of output PDF (auto-generated if None)
        page_size: Page size and orientation (defaults to config)
    
    Returns:
        Path to generated PDF or None if error
    """
    
    # Use config defaults if not provided
    credentials_file = credentials_file or Config.GOOGLE_CREDENTIALS_FILE
    spreadsheet_name = spreadsheet_name or Config.GOOGLE_SPREADSHEET_NAME
    worksheet_name = worksheet_name or Config.GOOGLE_WORKSHEET_NAME
    page_size = page_size or Config.PAGE_SIZE
    
    # Ensure output directory exists
    output_dir = Config.ensure_output_directory()
    
    # Validate configuration
    if not validate_config(credentials_file, spreadsheet_name):
        return None
    
    # Generate output filename if not provided
    if output_filename is None:
        timestamp = datetime.now().strftime("%Y-%m-%d")
        output_filename = f"{Config.OUTPUT_FILENAME_PREFIX}_{timestamp}.pdf"
    
    # Ensure output goes to configured directory
    if not os.path.dirname(output_filename):
        output_filename = os.path.join(output_dir, output_filename)
    
    try:
        # Step 1: Read data from Google Sheets
        print("Step 1: Connecting to Google Sheets")
        print("-" * 70)
        
        reader = GoogleSheetsReader(credentials_file, spreadsheet_name)
        employees_data = reader.connect_and_read(worksheet_name)
        
        if not employees_data:
            print("✗ No employee data retrieved. Exiting.")
            return None
        
        print()
        
        # Step 2: Build organization hierarchy
        print("Step 2: Building Organization Hierarchy")
        print("-" * 70)
        
        builder = OrgChartBuilder(employees_data)
        roots = builder.build_hierarchy()
        
        if not roots:
            print("✗ No root employees found. Check your data structure.")
            return None
        
        # Print statistics
        stats = builder.get_statistics()
        print(f"\nOrganization Statistics:")
        print(f"  Total Employees: {stats['total_employees']}")
        print(f"  Top Level: {stats['top_level']}")
        print(f"  Hierarchy Depth: {stats['max_depth']} levels")
        print(f"  Maximum Width: {stats['max_width']} employees")
        
        if stats['by_status']:
            print(f"\n  By Status:")
            for status, count in stats['by_status'].items():
                print(f"    {status}: {count}")
        
        print()
        
        # Step 3: Generate PDF
        print("Step 3: Generating PDF")
        print("-" * 70)
        
        exporter = PDFOrgChartExporter(
            builder, 
            output_filename=output_filename,
            page_size=page_size
        )
        
        output_path = exporter.generate()
        
        print()
        print("=" * 70)
        print("✓ SUCCESS!")
        print(f"  Generated: {output_path}")
        print(f"  File size: {os.path.getsize(output_path) / 1024:.1f} KB")
        print("=" * 70)
        
        return output_path
        
    except KeyboardInterrupt:
        print("\n\n✗ Operation cancelled by user")
        return None
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return None


def main():
    """Main entry point with command-line argument parsing"""
    
    parser = argparse.ArgumentParser(
        description='Generate organization chart PDF from Google Sheets',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python generate_orgchart.py
  python generate_orgchart.py --sheet "My Org Chart"
  python generate_orgchart.py --output report.pdf --page landscape_a4
  
Page Sizes:
  landscape_a3 (default) - Best for large organizations
  landscape_a4 - Compact view
  portrait_a3 - Vertical layout
  portrait_a4 - Smallest
        """
    )
    
    parser.add_argument(
        '--credentials',
        default=None,  # Will use Config.GOOGLE_CREDENTIALS_FILE
        help=f'Path to Google service account credentials JSON (default: from .env or {Config.GOOGLE_CREDENTIALS_FILE})'
    )
    
    parser.add_argument(
        '--sheet',
        default=None,  # Will use Config.GOOGLE_SPREADSHEET_NAME
        help=f'Name of Google Spreadsheet (default: from .env or {Config.GOOGLE_SPREADSHEET_NAME})'
    )
    
    parser.add_argument(
        '--worksheet',
        default=None,  # Will use Config.GOOGLE_WORKSHEET_NAME
        help=f'Name of worksheet containing employee data (default: from .env or {Config.GOOGLE_WORKSHEET_NAME})'
    )
    
    parser.add_argument(
        '--output',
        help=f'Output PDF filename (default: {Config.OUTPUT_FILENAME_PREFIX}_YYYY-MM-DD.pdf in {Config.OUTPUT_DIRECTORY})'
    )
    
    parser.add_argument(
        '--page',
        choices=['landscape_a3', 'landscape_a4', 'portrait_a3', 'portrait_a4'],
        default=None,  # Will use Config.PAGE_SIZE
        help=f'Page size and orientation (default: from .env or {Config.PAGE_SIZE})'
    )
    
    args = parser.parse_args()
    
    # Print banner
    print_banner()
    
    # Generate org chart
    output_path = generate_orgchart(
        credentials_file=args.credentials,
        spreadsheet_name=args.sheet,
        worksheet_name=args.worksheet,
        output_filename=args.output,
        page_size=args.page
    )
    
    # Exit with appropriate code
    sys.exit(0 if output_path else 1)


if __name__ == "__main__":
    main()
