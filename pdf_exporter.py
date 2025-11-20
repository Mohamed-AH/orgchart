"""
PDF Exporter Module
Generates organizational chart as PDF using reportlab
"""
from reportlab.lib.pagesizes import A4, landscape, A3
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
import math
from config import Config


class PDFOrgChartExporter:
    """Export organizational chart to PDF"""
    
    # Department color scheme - loaded from config
    DEPARTMENT_COLORS = Config.get_department_colors()
    
    def __init__(self, chart_builder, output_filename="orgchart.pdf", 
                 page_size='landscape_a3'):
        """
        Initialize PDF exporter
        
        Args:
            chart_builder: OrgChartBuilder instance with built hierarchy
            output_filename: Name of output PDF file
            page_size: 'landscape_a4', 'landscape_a3', 'portrait_a4', or 'portrait_a3'
        """
        self.builder = chart_builder
        self.output_filename = output_filename
        
        # Set page size
        if page_size == 'landscape_a3':
            self.page_width, self.page_height = landscape(A3)
        elif page_size == 'landscape_a4':
            self.page_width, self.page_height = landscape(A4)
        elif page_size == 'portrait_a3':
            self.page_width, self.page_height = A3
        else:  # default to portrait A4
            self.page_width, self.page_height = A4
        
        # Box dimensions
        self.box_width = 120
        self.box_height = 50
        self.horizontal_spacing = 40
        self.vertical_spacing = 80
        
        # Margins
        self.margin_top = 50
        self.margin_bottom = 50
        self.margin_left = 50
        self.margin_right = 50
        
        # Canvas
        self.c = None
    
    def get_department_color(self, department):
        """Get color for a department"""
        return HexColor(self.DEPARTMENT_COLORS.get(department, self.DEPARTMENT_COLORS['Default']))
    
    def calculate_layout(self):
        """
        Calculate positions for all employees
        Returns dictionary mapping employee to (x, y) coordinates
        """
        positions = {}
        
        # Calculate available space
        available_width = self.page_width - self.margin_left - self.margin_right
        available_height = self.page_height - self.margin_top - self.margin_bottom
        
        # Get employees by level
        by_level = self.builder.get_employees_by_level()
        max_level = max(by_level.keys()) if by_level else 0
        
        # Calculate vertical positions (evenly distributed)
        level_y_positions = {}
        if max_level > 0:
            vertical_step = available_height / (max_level + 1)
        else:
            vertical_step = available_height / 2
        
        for level in range(max_level + 1):
            level_y_positions[level] = self.page_height - self.margin_top - (level * vertical_step)
        
        # Position each employee
        def position_subtree(employee, parent_x=None):
            """Recursively position employee and their reports"""
            
            if not employee.reports:
                # Leaf node - will be positioned by parent
                return
            
            # Calculate width needed for all reports
            total_width = len(employee.reports) * self.box_width
            total_width += (len(employee.reports) - 1) * self.horizontal_spacing
            
            # Starting X position (centered under parent if exists)
            if parent_x is not None:
                start_x = parent_x - (total_width / 2)
            else:
                # Root - center on page
                start_x = (self.page_width - total_width) / 2
            
            # Position each report
            current_x = start_x
            for report in employee.reports:
                positions[report] = (current_x + self.box_width / 2, 
                                    level_y_positions[report.level])
                
                # Recursively position their reports
                position_subtree(report, current_x + self.box_width / 2)
                
                current_x += self.box_width + self.horizontal_spacing
        
        # Position root employees
        if self.builder.root_employees:
            # Calculate total width for all root employees
            total_root_width = len(self.builder.root_employees) * self.box_width
            total_root_width += (len(self.builder.root_employees) - 1) * self.horizontal_spacing
            
            root_start_x = (self.page_width - total_root_width) / 2
            current_x = root_start_x
            
            for root in self.builder.root_employees:
                positions[root] = (current_x + self.box_width / 2, 
                                  level_y_positions[0])
                position_subtree(root, current_x + self.box_width / 2)
                current_x += self.box_width + self.horizontal_spacing
        
        return positions
    
    def draw_box(self, x, y, employee):
        """Draw a single employee box"""
        
        # Calculate box corners (x, y is the center)
        left = x - self.box_width / 2
        bottom = y - self.box_height / 2
        
        # Determine fill color based on department
        fill_color = self.get_department_color(employee.department)
        
        # Adjust for vacant positions (lighter color)
        if employee.is_vacant():
            self.c.setDash(3, 3)  # Dashed border
            self.c.setFillColor(white)
        else:
            self.c.setDash()  # Solid border
            self.c.setFillColor(fill_color)
        
        # Draw box
        self.c.setStrokeColor(fill_color)
        self.c.setLineWidth(2)
        self.c.roundRect(left, bottom, self.box_width, self.box_height, 5, 
                        stroke=1, fill=1)
        
        # Reset dash pattern
        self.c.setDash()
        
        # Draw text
        self.c.setFillColor(white if not employee.is_vacant() else black)
        
        # Name (bold)
        self.c.setFont("Helvetica-Bold", 10)
        name_text = employee.name[:25]  # Truncate if too long
        text_width = self.c.stringWidth(name_text, "Helvetica-Bold", 10)
        text_x = x - text_width / 2
        self.c.drawString(text_x, y + 10, name_text)
        
        # Title (regular)
        self.c.setFont("Helvetica", 8)
        title_text = employee.title[:30]  # Truncate if too long
        text_width = self.c.stringWidth(title_text, "Helvetica", 8)
        text_x = x - text_width / 2
        self.c.drawString(text_x, y - 5, title_text)
        
        # Status indicator for vacant/leaving
        if employee.is_vacant():
            self.c.setFont("Helvetica-Bold", 7)
            self.c.setFillColor(HexColor('#FF0000'))
            status_text = "VACANT"
            text_width = self.c.stringWidth(status_text, "Helvetica-Bold", 7)
            text_x = x - text_width / 2
            self.c.drawString(text_x, y - 18, status_text)
        elif employee.is_leaving():
            self.c.setFont("Helvetica-Bold", 7)
            self.c.setFillColor(HexColor('#FFA500'))
            status_text = "LEAVING"
            text_width = self.c.stringWidth(status_text, "Helvetica-Bold", 7)
            text_x = x - text_width / 2
            self.c.drawString(text_x, y - 18, status_text)
    
    def draw_connection(self, parent_pos, child_pos):
        """Draw connection line from parent to child"""
        parent_x, parent_y = parent_pos
        child_x, child_y = child_pos
        
        # Draw line from bottom of parent to top of child
        parent_bottom = parent_y - self.box_height / 2
        child_top = child_y + self.box_height / 2
        
        self.c.setStrokeColor(HexColor('#666666'))
        self.c.setLineWidth(1.5)
        
        # Vertical line from parent
        mid_y = (parent_bottom + child_top) / 2
        
        # Draw L-shaped connector
        self.c.line(parent_x, parent_bottom, parent_x, mid_y)  # Vertical from parent
        self.c.line(parent_x, mid_y, child_x, mid_y)  # Horizontal
        self.c.line(child_x, mid_y, child_x, child_top)  # Vertical to child
    
    def draw_header(self):
        """Draw header with title and date"""
        self.c.setFont("Helvetica-Bold", 16)
        self.c.setFillColor(HexColor('#2E5090'))
        
        # Title
        title = "BT GROUP - Projects Delivery Organization Chart"
        title_width = self.c.stringWidth(title, "Helvetica-Bold", 16)
        title_x = (self.page_width - title_width) / 2
        self.c.drawString(title_x, self.page_height - 30, title)
        
        # Date
        self.c.setFont("Helvetica", 10)
        self.c.setFillColor(black)
        date_text = f"Generated: {datetime.now().strftime('%B %d, %Y')}"
        date_width = self.c.stringWidth(date_text, "Helvetica", 10)
        date_x = self.page_width - self.margin_right - date_width
        self.c.drawString(date_x, self.page_height - 30, date_text)
    
    def draw_legend(self):
        """Draw legend for status indicators"""
        legend_x = self.margin_left
        legend_y = 30
        
        self.c.setFont("Helvetica-Bold", 9)
        self.c.setFillColor(black)
        self.c.drawString(legend_x, legend_y, "Legend:")
        
        # Active (filled box)
        self.c.setFillColor(self.get_department_color('Default'))
        self.c.setStrokeColor(self.get_department_color('Default'))
        self.c.roundRect(legend_x + 50, legend_y - 5, 30, 12, 2, stroke=1, fill=1)
        self.c.setFillColor(white)
        self.c.setFont("Helvetica", 7)
        self.c.drawString(legend_x + 56, legend_y, "Active")
        
        # Vacant (dashed box)
        self.c.setFillColor(white)
        self.c.setStrokeColor(self.get_department_color('Default'))
        self.c.setDash(2, 2)
        self.c.roundRect(legend_x + 120, legend_y - 5, 30, 12, 2, stroke=1, fill=1)
        self.c.setDash()
        self.c.setFillColor(black)
        self.c.drawString(legend_x + 123, legend_y, "Vacant")
        
        self.c.setFillColor(black)
    
    def generate(self):
        """Generate the complete PDF"""
        
        print(f"\nGenerating PDF: {self.output_filename}")
        
        # Create canvas
        self.c = canvas.Canvas(self.output_filename, 
                              pagesize=(self.page_width, self.page_height))
        
        # Draw header
        self.draw_header()
        
        # Calculate positions
        positions = self.calculate_layout()
        
        # Draw connections first (so they appear behind boxes)
        for employee, pos in positions.items():
            if employee.manager_id and employee.manager_id in self.builder.employees:
                manager = self.builder.employees[employee.manager_id]
                if manager in positions:
                    self.draw_connection(positions[manager], pos)
        
        # Draw all boxes
        for employee, pos in positions.items():
            self.draw_box(pos[0], pos[1], employee)
        
        # Draw legend
        self.draw_legend()
        
        # Save
        self.c.save()
        
        print(f"✓ PDF generated successfully: {self.output_filename}")
        print(f"  Page size: {self.page_width:.0f} x {self.page_height:.0f} points")
        print(f"  Employees rendered: {len(positions)}")
        
        return self.output_filename


# Example usage and testing
if __name__ == "__main__":
    from chart_builder import OrgChartBuilder
    
    # Test with sample data
    sample_data = [
        {'Employee_ID': 1, 'Full_Name': 'Ahmed Talha', 'Title': 'Head of Operations', 
         'Manager_ID': None, 'Department': 'Management', 'Status': 'Active'},
        {'Employee_ID': 2, 'Full_Name': 'Saleem El-Wazeer', 'Title': 'LC DME 1', 
         'Manager_ID': 1, 'Department': 'LC', 'Status': 'Active'},
        {'Employee_ID': 3, 'Full_Name': 'Bashara Basheer', 'Title': 'Technical Engineer', 
         'Manager_ID': 2, 'Department': 'LC', 'Status': 'Active'},
        {'Employee_ID': 4, 'Full_Name': 'John Doe', 'Title': 'Senior Engineer', 
         'Manager_ID': 2, 'Department': 'LC', 'Status': 'Vacant'},
    ]
    
    builder = OrgChartBuilder(sample_data)
    builder.build_hierarchy()
    
    exporter = PDFOrgChartExporter(builder, "test_orgchart.pdf")
    exporter.generate()
