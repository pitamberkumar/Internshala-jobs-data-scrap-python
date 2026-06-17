
# DESIGNING PROCESS 
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# 1. LOADING THE EXCEL FILE 
file_name = "Internshala_Jobs_Fast_2.xlsx"
wb = openpyxl.load_workbook(file_name)
ws = wb.active

# 🛠️ HELPER FUNCTION: For remove the numbers from the stipend
def get_stipend_number(stipend_str):
    if not stipend_str or "no stipend" in str(stipend_str).lower():
        return 0
    # From the text extract only numbers (just like- '₹ 8,000 /month' -> 8000)
    cleaned = "".join([c for c in str(stipend_str) if c.isdigit()])
    if cleaned:
        return int(cleaned)
    return 0

# 2. DESIGNING STYLES 
header_font = Font(name="Calibri", size=12, bold=True, color="FFFFFF") # Size 12 for Header
header_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid") # Professional Navy Blue

data_font = Font(name="Calibri", size=11.5) # Size 11.5 for Data as requested

# Soft Yellow color (Eye-soothing yellow)
yellow_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid") 

center_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)



#  Border thick (Medium)
thick_side = Side(border_style="medium", color="7F7F7F")
cell_border = Border(left=thick_side, right=thick_side, top=thick_side, bottom=thick_side)

# 3. APPLY HEADER STYLING (Row 1)
for cell in ws[1]:
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = center_alignment
    cell.border = cell_border

# 4. APPLY DATA STYLING & YELLOW HIGHLIGHT LOGIC

for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
    
    # Internshala is Monthly Stipend Column 4 (D) par hai
    stipend_value_text = row[3].value 
    numeric_stipend = get_stipend_number(stipend_value_text)
    
    # Condition: If salary is less than 10,000 then write negotiable/unpaidd
 
    is_low_salary = numeric_stipend < 10000 or "unpaid" in str(stipend_value_text).lower()

    for cell in row:
        cell.font = data_font
        cell.border = cell_border
        
        
        if is_low_salary:
            cell.fill = yellow_fill
            
        # Alignment settings
        if cell.column in [3, 4, 5]: # Location, Stipend, Duration center setting
            cell.alignment = center_alignment
        else:
            cell.alignment = left_alignment


# ==========================================
# 🛠️ FIXED STEP 5: COLUMNS WIDTH & ROW HEIGHTS OPTIMIZATION
# ==========================================

# A. Fix the column width for adjusting the text 
ws.column_dimensions['A'].width = 25  # Job Title
ws.column_dimensions['B'].width = 25  # Company Name
ws.column_dimensions['C'].width = 20  # Location
ws.column_dimensions['D'].width = 22  # Monthly Stipend
ws.column_dimensions['E'].width = 15  # Duration
ws.column_dimensions['F'].width = 55  # About Job (Ise bada kiya taaki row height na badhe)
ws.column_dimensions['G'].width = 35  # Job Skill

# B. Standard the header height
ws.row_dimensions[1].height = 28

# C. Limits the rows data height 
for row_idx in range(2, ws.max_row + 1):
   # fix the height of the row 
    ws.row_dimensions[row_idx].height = 65

# 6. FINAL FILE SAVE
designed_file = "Internshala_Designed_Data_22.xlsx"
wb.save(designed_file)

print(f"\nWow Pitamber ji! Aapki shaandar Designed Excel file '{designed_file}' tayaar ho gayi hai.")