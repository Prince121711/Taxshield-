import pytesseract
import re
import cv2
from utils.image_preprocess import preprocess_image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# =========================
# MAIN OCR FUNCTION
# =========================
def extract_bill_data(image_path):

    # Preprocess image (includes resize)
    processed_image = preprocess_image(image_path)

    # OCR TEXT
    text = pytesseract.image_to_string(
        processed_image,
        config="--oem 3 --psm 4"
    )

    # ✅ Step 5: Clean text
    text = text.replace("\n\n", "\n").strip()

    print("OCR TEXT:\n", text)  # Debug

    # 🔥 OCR DATA (for accuracy)
    data = pytesseract.image_to_data(
        processed_image,
        config="--oem 3 --psm 6",
        output_type=pytesseract.Output.DICT
    )

    confidence = get_ocr_confidence(data)

    # Extract values
    amount = extract_amount(text)
    date = extract_date(text)
    vendor = extract_vendor(text)

    # Accuracy calculation
    amount_score = validate_amount(amount)
    accuracy = calculate_accuracy(confidence, amount_score)

    return {
        "raw_text": text,
        "amount": amount,
        "date": date,
        "vendor": vendor,
        "ocr_confidence": round(confidence, 2),
        "accuracy_score": round(accuracy, 2)
    }


# =========================
# STEP 5: FILTER GARBAGE NUMBERS
# =========================
def clean_numbers(numbers):

    valid = []

    for n in numbers:
        val = float(n)

        if val < 100000:   # filter unrealistic numbers
            valid.append(val)

    return valid


# =========================
# STEP 6: SMART AMOUNT EXTRACTION
# =========================
def extract_amount(text):

    lines = text.lower().split("\n")

    # ✅ Focus on bottom of bill
    lines = lines[-10:]

    keywords = [
        "net payable",
        "net amount",
        "grand total",
        "total amount",
        "total"
    ]

    # 🔍 Keyword-based search
    for line in lines:
        for key in keywords:
            if key in line:

                numbers = re.findall(r'\d+\.\d+|\d+', line)

                numbers = clean_numbers(numbers)

                if numbers:
                    return numbers[-1]

    # 🔁 Fallback
    numbers = re.findall(r'\d+\.\d+', text)

    numbers = clean_numbers(numbers)

    if numbers:
        return numbers[-1]

    return None


# =========================
# DATE EXTRACTION
# =========================
def extract_date(text):

    date_pattern = r'\d{1,2}/\d{1,2}/\d{2,4}'

    match = re.search(date_pattern, text)

    if match:
        return match.group()

    return None


# =========================
# VENDOR EXTRACTION
# =========================
def extract_vendor(text):

    lines = text.split("\n")

    for line in lines[:5]:
        if len(line.strip()) > 3 and not any(char.isdigit() for char in line):
            return line.strip()

    return "Unknown Vendor"


# =========================
# OCR CONFIDENCE
# =========================
def get_ocr_confidence(data):

    confidences = []

    for conf in data["conf"]:
        if conf != "-1":
            confidences.append(int(conf))

    if confidences:
        return sum(confidences) / len(confidences)

    return 0


# =========================
# VALIDATE AMOUNT
# =========================
def validate_amount(amount):

    if amount is None:
        return 0

    if amount <= 0:
        return 0

    if amount > 100000:
        return 0

    return 100


# =========================
# FINAL ACCURACY SCORE
# =========================
def calculate_accuracy(confidence, amount_score):

    return (confidence * 0.7) + (amount_score * 0.3)