import os
from PyPDF2 import PdfReader
from docx import Document


class FileProcessor:
    @staticmethod
    def read_file(file_path):
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")

            if file_path.endswith('.pdf'):
                return FileProcessor._read_pdf(file_path)
            elif file_path.endswith('.docx'):
                return FileProcessor._read_docx(file_path)
            return FileProcessor._read_text(file_path)

        except Exception as e:
            raise Exception(f"Failed to read file: {str(e)}")

    @staticmethod
    def _read_pdf(file_path):
        with open(file_path, 'rb') as f:
            reader = PdfReader(f)
            return ''.join(page.extract_text() or "" for page in reader.pages)

    @staticmethod
    def _read_docx(file_path):
        doc = Document(file_path)
        return '\n'.join(para.text for para in doc.paragraphs if para.text)

    @staticmethod
    def _read_text(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()