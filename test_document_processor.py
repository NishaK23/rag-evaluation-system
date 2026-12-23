from src.document_processor import extract_text

with open("documents/NISHA_K.pdf", "rb") as file:

    extracted_text = extract_text(file)

    print("Extracted Text:")
    print(extracted_text)