"""
Export utilities for generating Excel and PDF reports
"""
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from datetime import datetime
import io


def export_students_to_excel(students):
    """Export students data to Excel"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Students"
    
    # Add header
    headers = ['Name', 'Email', 'Phone', 'Course', 'Grade', 'Enrollment Date']
    ws.append(headers)
    
    # Style header
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Add data
    for student in students:
        enrollment_date = student.get('enrollment_date', '')
        if hasattr(enrollment_date, 'strftime'):
            enrollment_date = enrollment_date.strftime('%Y-%m-%d')
        
        ws.append([
            student.get('name', ''),
            student.get('email', ''),
            student.get('phone', ''),
            student.get('course', ''),
            student.get('grade', ''),
            enrollment_date
        ])
    
    # Adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(cell.value)
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Save to BytesIO
    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    return output


def export_students_to_pdf(students):
    """Export students data to PDF"""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#4472C4'),
        spaceAfter=30,
        alignment=1  # Center
    )
    
    # Add title
    title = Paragraph("Student Management System - Student List", title_style)
    elements.append(title)
    
    # Add generation date
    date_text = f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}"
    date_para = Paragraph(date_text, styles['Normal'])
    elements.append(date_para)
    elements.append(Spacer(1, 0.3*inch))
    
    # Prepare table data
    data = [['Name', 'Email', 'Phone', 'Course', 'Grade']]
    
    for student in students:
        data.append([
            student.get('name', ''),
            student.get('email', ''),
            student.get('phone', ''),
            student.get('course', ''),
            student.get('grade', '')
        ])
    
    # Create table
    table = Table(data, colWidths=[1.5*inch, 2*inch, 1.2*inch, 1.8*inch, 0.8*inch])
    
    # Style table
    table.setStyle(TableStyle([
        # Header styling
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4472C4')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
        # Data styling
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F0F0F0')]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
    ]))
    
    elements.append(table)
    
    # Add footer
    elements.append(Spacer(1, 0.5*inch))
    footer_text = f"Total Students: {len(students)}"
    footer = Paragraph(footer_text, styles['Normal'])
    elements.append(footer)
    
    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer


def export_attendance_to_excel(attendance_records, title="Attendance Report"):
    """Export attendance data to Excel"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Attendance"
    
    # Add title
    ws.merge_cells('A1:E1')
    title_cell = ws['A1']
    title_cell.value = title
    title_cell.font = Font(bold=True, size=16, color="4472C4")
    title_cell.alignment = Alignment(horizontal='center', vertical='center')
    ws.row_dimensions[1].height = 30
    
    # Add header
    headers = ['Student Name', 'Date', 'Status', 'Remarks']
    ws.append([])  # Empty row
    ws.append(headers)
    
    # Style header
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    for cell in ws[3]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Add data
    for record in attendance_records:
        date = record.get('date', '')
        if hasattr(date, 'strftime'):
            date = date.strftime('%Y-%m-%d')
        
        ws.append([
            record.get('student_name', ''),
            date,
            record.get('status', '').upper(),
            record.get('remarks', '')
        ])
    
    # Adjust column widths
    ws.column_dimensions['A'].width = 25
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['C'].width = 12
    ws.column_dimensions['D'].width = 40
    
    # Save to BytesIO
    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    return output


def export_assignments_to_excel(assignments):
    """Export assignments data to Excel"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Assignments"
    
    # Add header
    headers = ['Title', 'Course', 'Due Date', 'Total Marks', 'Created Date']
    ws.append(headers)
    
    # Style header
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Add data
    for assignment in assignments:
        due_date = assignment.get('due_date', '')
        created_date = assignment.get('created_date', '')
        
        if hasattr(due_date, 'strftime'):
            due_date = due_date.strftime('%Y-%m-%d')
        if hasattr(created_date, 'strftime'):
            created_date = created_date.strftime('%Y-%m-%d')
        
        ws.append([
            assignment.get('title', ''),
            assignment.get('course', ''),
            due_date,
            assignment.get('total_marks', ''),
            created_date
        ])
    
    # Adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(cell.value)
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Save to BytesIO
    output = io.BytesIO()
    wb.save(output)
    output.seek(0)
    return output

