import whisper
import re

model = whisper.load_model("base")


def process_voice_expense(audio_path):

    result = model.transcribe(audio_path)

    text = result["text"].lower()

    item = extract_item(text)
    amount = extract_amount(text)

    return {
        "text": text,
        "item": item,
        "amount": amount
    }


def extract_amount(text):

    match = re.findall(r'\d+', text)

    if match:
        return int(match[0])

    return None


def extract_item(text):

    words = text.split()

    ignore = ["for", "rupees", "rs", "bought", "buy"]

    items = [w for w in words if w not in ignore and not w.isdigit()]

    if items:
        return items[0]

    return "unknown"