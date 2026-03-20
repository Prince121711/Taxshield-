from reportlab.pdfgen import canvas


def generate_financial_report(file_path, income, expense, profit, tax):

    c = canvas.Canvas(file_path)

    c.setFont("Helvetica", 14)

    c.drawString(100, 800, "TaxShield Financial Report")

    c.setFont("Helvetica", 12)

    c.drawString(100, 750, f"Total Income: ₹{income}")
    c.drawString(100, 720, f"Total Expense: ₹{expense}")
    c.drawString(100, 690, f"Profit: ₹{profit}")
    c.drawString(100, 660, f"Estimated Tax: ₹{tax}")

    c.save()