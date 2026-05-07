import os
from typing import List
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    UnstructuredExcelLoader,
    WebBaseLoader,
    TextLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from .config import CHUNK_SIZE, CHUNK_OVERLAP
from .utils import print_info, print_error

def load_document(file_path: str) -> List[Document]:
    """Tek bir dosyayı yükler."""
    ext = os.path.splitext(file_path)[1].lower()
    try:
        if ext == ".pdf":
            loader = PyPDFLoader(file_path)
        elif ext == ".docx":
            loader = Docx2txtLoader(file_path)
        elif ext == ".xlsx":
            loader = UnstructuredExcelLoader(file_path)
        elif ext == ".txt" or ext == ".md":
            loader = TextLoader(file_path, encoding="utf-8")
        else:
            print_error(f"Desteklenmeyen dosya formatı: {file_path}")
            return []
        
        return loader.load()
    except Exception as e:
        print_error(f"{file_path} yüklenirken hata oluştu: {str(e)}")
        return []

def load_from_web(urls: List[str]) -> List[Document]:
    """Web sitelerinden veri çeker."""
    documents = []
    for url in urls:
        try:
            loader = WebBaseLoader(url)
            documents.extend(loader.load())
        except Exception as e:
            print_error(f"{url} yüklenirken hata oluştu: {str(e)}")
    return documents

def split_documents(documents: List[Document]) -> List[Document]:
    """Dökümanları vektör veritabanı için parçalara böler."""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""]
    )
    return text_splitter.split_documents(documents)

def process_data_directory(directory_path: str) -> List[Document]:
    """Verilen klasördeki tüm desteklenen dosyaları yükler."""
    all_docs = []
    if not os.path.exists(directory_path):
        print_error(f"Klasör bulunamadı: {directory_path}")
        return []

    for root, _, files in os.walk(directory_path):
        for file in files:
            file_path = os.path.join(root, file)
            print_info(f"Yükleniyor: {file_path}")
            docs = load_document(file_path)
            all_docs.extend(docs)
            
    return all_docs
