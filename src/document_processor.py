# 1. Import required libraries
from pypdf import PdfReader
from docx import Document
import pandas as pd 

#2. PDF Extraction 
def extract_pdf(uploaded_file):
    uploaded_file.seek(0)
    pdf_reader= PdfReader(uploaded_file)
    extracted_text="" 
    for page in pdf_reader.pages:
        #Iterates through every page in the PDF.
        text=page.extract_text()
        #Extracts readable text from the current page.
        if text:
            extracted_text+=text + "\n"
        #Checks whether text exists and appends it to our result.
    return extracted_text
#Returns all extracted text.

#Important: Scanned PDFs containing only images may not produce readable text. 
#We'll need OCR support later.

#3.DOCX EXTRACTION 
def extract_docx(uploaded_file):
    uploaded_file.seek(0)
    document=Document(uploaded_file)
 #opens a word doc
    extracted_text = ""
    for paragraph in document.paragraphs:
       extracted_text+=paragraph.text+"\n"
#extracts text from each paragraph 

#We also added table extraction
    for table in document.tables:
      for row in table.rows:
        row_text = "|".join(
            cell.text for cell in row.cells
        )
        extracted_text += row_text + "\n"
        
    return extracted_text
#Combines the text from individual cells into one readable row.
#This is useful because business documents frequently 
# contain tables.

# 4. TXT EXTRACTION


def extract_txt(uploaded_file):

    uploaded_file.seek(0)

    content = uploaded_file.read()
    return content.decode("utf-8")

#read() reads the file's bytes.
# decode("utf-8") converts those bytes into readable text.

# 5. MARKDOWN EXTRACTION

def extract_md(uploaded_file):

    uploaded_file.seek(0)

    content = uploaded_file.read()

    return content.decode("utf-8")


# ==========================================
# 6. MAIN EXTRACTION FUNCTION
# ==========================================

def extract_text(uploaded_file):

    filename = uploaded_file.name.lower()

    extension = "." + filename.split(".")[-1]

    extractors = {
        ".pdf": extract_pdf,
        ".docx": extract_docx,
        ".txt": extract_txt,
        ".md": extract_md
    }
#This dictionary maps each extension to its corresponding function.
    if extension not in extractors:
        raise ValueError("Unsupported file format.")

    extracted_text = extractors[extension](uploaded_file)

    return extracted_text

