# Loading resume from a specified file path

from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
import os

def load_resume(path = r"c:\Users\Muralikrishna\Downloads\Murali_Krishna_Data_Scientist_resume 2.pdf"):
    ext = os.path.splitext(path)[1].lower()

    if ext == ".pdf":
        loader = PyPDFLoader(path)
    elif ext == ".docx":
        loader = Docx2txtLoader(path)
    elif ext == ".txt":
        loader = TextLoader(path, encoding="utf-8")
    else:
        raise ValueError("Unsupported resume format")

    return loader.load()
