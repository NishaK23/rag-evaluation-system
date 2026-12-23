#a .Python set containing the file formats our application supports.
ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt", ".md"}
#b .Maximum file size
MAX_FILE_SIZE=10*1024*1024  #10MB

#C. File extension
# C. File validation function
def validate_file(uploaded_file):

    # Check whether a file was uploaded
    if uploaded_file is None:
        return False, "No file uploaded."

    # Get filename and extension
    filename = uploaded_file.name.lower()
    extension = "." + filename.split(".")[-1]
    #Suppose the filename is:
    #Company_Report.PDF
    #- lower() converts it to lowercase.
    #- split(".") separates the filename at the dot.
    #- [-1] selects the last part.
    # We add . to get .pdf.

    # D. Check file extension
    if extension not in ALLOWED_EXTENSIONS:
        return False, "Unsupported file format."

    #If the format isn't supported, the function returns:
    #False = Validation failed.
    #True = Validation passed.
    #The second returned value explains the result.
    #Note: Extension checking is an initial check, not a guarantee that the file's actual contents match its extension. 
    # We'll add stronger content checks later.
    
    # E. Check file size
    if uploaded_file.size > MAX_FILE_SIZE:
        return False, "File exceeds the 10 MB limit."

    # F. Check empty file
    if uploaded_file.size == 0:
        return False, "Uploaded file is empty."

    return True, "File is valid."
