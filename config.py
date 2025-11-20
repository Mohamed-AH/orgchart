"""
Configuration Module
Loads settings from environment variables with fallback to defaults
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file if it exists
load_dotenv()


class Config:
    """Application configuration from environment variables"""
    
    # Google Sheets Configuration
    GOOGLE_CREDENTIALS_FILE = os.getenv('GOOGLE_CREDENTIALS_FILE', 'credentials.json')
    GOOGLE_SPREADSHEET_NAME = os.getenv('GOOGLE_SPREADSHEET_NAME', 'BT Org Chart Data')
    GOOGLE_WORKSHEET_NAME = os.getenv('GOOGLE_WORKSHEET_NAME', 'Employees')
    
    # Output Configuration
    OUTPUT_DIRECTORY = os.getenv('OUTPUT_DIRECTORY', './outputs')
    OUTPUT_FILENAME_PREFIX = os.getenv('OUTPUT_FILENAME_PREFIX', 'orgchart')
    PAGE_SIZE = os.getenv('PAGE_SIZE', 'landscape_a3')
    
    # Department Colors (optional customization)
    COLOR_MANAGEMENT = os.getenv('COLOR_MANAGEMENT', '#2E5090')
    COLOR_LC = os.getenv('COLOR_LC', '#4A7BA7')
    COLOR_FAS = os.getenv('COLOR_FAS', '#6B8E23')
    COLOR_SARACC = os.getenv('COLOR_SARACC', '#8B4513')
    COLOR_PROJECTS = os.getenv('COLOR_PROJECTS', '#2F4F4F')
    COLOR_ENGINEERING = os.getenv('COLOR_ENGINEERING', '#483D8B')
    COLOR_DEFAULT = os.getenv('COLOR_DEFAULT', '#4682B4')
    
    @classmethod
    def get_department_colors(cls):
        """Get department color mapping"""
        return {
            'Management': cls.COLOR_MANAGEMENT,
            'LC': cls.COLOR_LC,
            'FAS': cls.COLOR_FAS,
            'Saracc': cls.COLOR_SARACC,
            'Projects': cls.COLOR_PROJECTS,
            'Engineering': cls.COLOR_ENGINEERING,
            'Default': cls.COLOR_DEFAULT
        }
    
    @classmethod
    def ensure_output_directory(cls):
        """Create output directory if it doesn't exist"""
        output_dir = Path(cls.OUTPUT_DIRECTORY)
        output_dir.mkdir(parents=True, exist_ok=True)
        return output_dir
    
    @classmethod
    def validate(cls):
        """Validate configuration"""
        errors = []
        
        # Check credentials file exists
        if not os.path.exists(cls.GOOGLE_CREDENTIALS_FILE):
            errors.append(f"Credentials file not found: {cls.GOOGLE_CREDENTIALS_FILE}")
        
        # Validate page size
        valid_page_sizes = ['landscape_a3', 'landscape_a4', 'portrait_a3', 'portrait_a4']
        if cls.PAGE_SIZE not in valid_page_sizes:
            errors.append(f"Invalid PAGE_SIZE: {cls.PAGE_SIZE}. Must be one of: {valid_page_sizes}")
        
        return errors
    
    @classmethod
    def print_config(cls):
        """Print current configuration (for debugging)"""
        print("Current Configuration:")
        print(f"  Credentials File: {cls.GOOGLE_CREDENTIALS_FILE}")
        print(f"  Spreadsheet Name: {cls.GOOGLE_SPREADSHEET_NAME}")
        print(f"  Worksheet Name: {cls.GOOGLE_WORKSHEET_NAME}")
        print(f"  Output Directory: {cls.OUTPUT_DIRECTORY}")
        print(f"  Output Prefix: {cls.OUTPUT_FILENAME_PREFIX}")
        print(f"  Page Size: {cls.PAGE_SIZE}")


# Example usage
if __name__ == "__main__":
    Config.print_config()
    
    errors = Config.validate()
    if errors:
        print("\nConfiguration Errors:")
        for error in errors:
            print(f"  - {error}")
    else:
        print("\n✓ Configuration is valid")
