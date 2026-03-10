from pypdf import PdfReader
from docx import Document
import io

def extract_text_from_file(file_storage):
    """
    Extracts text from a Flask FileStorage object (PDF, DOCX, or TXT).
    """
    filename = file_storage.filename.lower()
    text = ""

    try:
        if filename.endswith('.pdf'):
            reader = PdfReader(file_storage)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        
        elif filename.endswith('.docx'):
            # python-docx expects a file-like object or path
            doc = Document(file_storage)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
                
        elif filename.endswith('.txt'):
            text = file_storage.read().decode('utf-8', errors='ignore')
            
        else:
            return None
            
    except Exception as e:
        print(f"Error extracting text: {e}")
        return None

    return text.strip()
