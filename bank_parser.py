import pdfplumber
import re

def extract_bank_income(pdf_path):

    transactions = []

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            lines = text.split("\n")

            for line in lines:

                if "UPI" in line or "credit" in line.lower():

                    numbers = re.findall(r'\d+', line)

                    if numbers:

                        amount = int(numbers[-1])

                        transactions.append(amount)

    return transactions