
import re
from pypdf import PdfReader


# 1. Extract text from PDF
def extract_text_from_pdf(file_path):

    try:
        reader = PdfReader(file_path)

        extracted_text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                extracted_text += page_text + "\n"

        return extracted_text.strip()

    except Exception as e:
        print("PDF Extraction Error:", e)
        return ""


# 2. Extract email
def extract_email(text):

    pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
    emails = re.findall(pattern, text)

    if emails:
        return emails[0]

    return None


# 3. Extract Indian phone number
def extract_phone(text):

    pattern = r'(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)'
    phones = re.findall(pattern, text)

    if phones:
        return phones[0]

    return None


# 4. Extract dates
def extract_dates(text):

    date_patterns = [
        r'\b\d{2}[/-]\d{2}[/-]\d{4}\b',
        r'\b\d{4}[/-]\d{2}[/-]\d{2}\b'
    ]

    dates = []

    for pattern in date_patterns:
        found_dates = re.findall(pattern, text)

        for date in found_dates:
            if date not in dates:
                dates.append(date)

    return dates


# 5. Extract all document information
def extract_document_information(file_path):

    text = extract_text_from_pdf(file_path)

    information = {
        'text': text,
        'email': extract_email(text),
        'phone': extract_phone(text),
        'dates': extract_dates(text)
    }

    return information
