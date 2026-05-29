import pandas as pd
from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.platypus import Spacer
from reportlab.platypus import Table
from reportlab.platypus import TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
student_data = pd.read_csv("data.csv")
# calculating average marks
Python_avg = student_data["Python"].mean()
Web_avg = student_data["Web"].mean()
Java_avg = student_data["Java"].mean()
Django_avg = student_data["Django"].mean()


student_data["Total"] = (
    student_data["Python"] +
    student_data["Web"] +
    student_data["Java"] +
    student_data["Django"]
    )
#create pdf file
pdf = SimpleDocTemplate("student_report.pdf")
#getting style
styles = getSampleStyleSheet()
#empty list creating
content = []
#heading
heading = Paragraph(
    "Student Report",
    styles['Title']
)
#paragraph
content.append(heading)
content.append(Spacer(2,15))
#table data
table_data = [list(student_data.columns)]
table_data += student_data.values.tolist()
#create table
table = Table(table_data)
#style table
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
    ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER')

]))
#ADD TABLE
content.append(table)
content.append(Spacer(2,15))
#paragraph analysis
analysis = Paragraph(
    f"""
    Average Python Marks : {Python_avg:.2f}<br/>
    Average Web Marks : {Web_avg:.2f}<br/>
    Average Java Marks : {Java_avg:.2f}<br/>
    Average Django Marks : {Django_avg:.2f}
    """,
    styles['BodyText']

)
#add analysis
content.append(analysis)
#generate pdf
pdf.build(content)
print("PDF generated successfully")