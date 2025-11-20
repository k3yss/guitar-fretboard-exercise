import random
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER

def generate_exercise_data():
    """Generate one exercise worth of data (12 rows) with no repeated fret numbers"""
    exercise_data = []

    # Create list of available fret numbers (1-12)
    available_frets = list(range(1, 13))
    random.shuffle(available_frets)

    for i in range(12):
        # Use the shuffled fret numbers - each number appears exactly once
        fret1 = available_frets[i]

        # Create a second shuffled list for the second column
        if i == 0:
            available_frets_2 = list(range(1, 13))
            random.shuffle(available_frets_2)
        fret2 = available_frets_2[i]

        exercise_data.append([fret1, '', fret2, ''])
    return exercise_data

def create_exercise_table(day_num, direction):
    """Create a table for one exercise"""
    # Create header
    header = [['Frets', f'{direction}', 'Frets', f'{direction}']]
    
    # Generate exercise data
    data = generate_exercise_data()
    
    # Combine header and data
    table_data = header + data
    
    # Create table with specific column widths
    col_widths = [0.7*inch, 1.8*inch, 0.7*inch, 1.8*inch]
    table = Table(table_data, colWidths=col_widths)
    
    # Style the table with boxes
    table.setStyle(TableStyle([
        # Header styling
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        
        # Add boxes around all cells
        ('GRID', (0, 0), (-1, -1), 1.5, colors.black),
        ('BOX', (0, 0), (-1, -1), 2, colors.black),
        
        # Add padding - reduced for compactness
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        
        # Alternate row colors for data rows
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.Color(0.95, 0.95, 0.95)]),
    ]))
    
    return table

def generate_fretboard_exercises(num_days=30, output_filename="fretboard_exercises.pdf"):
    """Generate a PDF with fretboard exercises, 2 per page"""
    
    # Create PDF
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=letter,
        topMargin=0.5*inch,
        bottomMargin=0.5*inch,
        leftMargin=0.75*inch,
        rightMargin=0.75*inch
    )
    
    # Create custom styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    day_style = ParagraphStyle(
        'DayTitle',
        parent=styles['Heading2'],
        fontSize=12,
        textColor=colors.HexColor('#34495e'),
        spaceAfter=4,
        spaceBefore=8,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Build the story (content)
    story = []
    
    # Add main title on first page
    story.append(Paragraph("Guitar Fretboard Exercise", title_style))
    story.append(Paragraph("Learning all the notes on the fretboard", styles['Heading2']))
    story.append(Spacer(1, 0.3*inch))
    
    # Generate exercises - 2 per page
    for i in range(0, num_days, 2):
        day1 = i + 1
        day2 = i + 2 if i + 1 < num_days else None
        
        # First exercise on the page
        story.append(Paragraph(f"Day {day1}", day_style))
        story.append(Spacer(1, 0.05*inch))
        story.append(create_exercise_table(day1, "e to E (1 to 6)"))
        story.append(Spacer(1, 0.2*inch))
        
        # Second exercise on the page (if it exists)
        if day2:
            story.append(Paragraph(f"Day {day2}", day_style))
            story.append(Spacer(1, 0.05*inch))
            story.append(create_exercise_table(day2, "E to e (6 to 1)"))
            
            # Add page break except for the last page
            if day2 < num_days:
                story.append(PageBreak())
    
    # Build the PDF
    doc.build(story)
    print(f"PDF generated: {output_filename}")
    return output_filename

# Generate the exercises
if __name__ == "__main__":
    generate_fretboard_exercises(num_days=30, output_filename="fretboard_exercises_improved.pdf")
