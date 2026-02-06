import os

class ResumeParser:
    """
    Simple resume parser. Currently supports text files.
    Can be extended for PDF/DOCX using libraries like PyPDF2.
    """
    def __init__(self, file_path):
        self.file_path = file_path

    def get_text(self):
        """
        Reads the content of the resume file.
        """
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Resume file not found at {self.file_path}")

        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {str(e)}"
