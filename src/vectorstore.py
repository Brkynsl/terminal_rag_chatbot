import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
from typing import List
from .config import EMBEDDING_MODEL_NAME, VECTOR_DB_PATH
from .utils import print_info

def get_embeddings():
    """Embedding modelini yükler."""
    print_info(f"Embedding modeli yükleniyor: {EMBEDDING_MODEL_NAME}")
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME,
        model_kwargs={'device': 'cpu'}, # GPU varsa 'cuda' yapılabilir
        encode_kwargs={'normalize_embeddings': True}
    )

def create_vector_db(documents: List[Document], force_rebuild=False):
    """Vektör veritabanını oluşturur veya günceller."""
    if not documents:
        print_info("İşlenecek döküman bulunamadı.")
        return None

    embeddings = get_embeddings()
    
    if os.path.exists(VECTOR_DB_PATH) and not force_rebuild:
        print_info("Mevcut vektör veritabanı yükleniyor...")
        try:
            vector_db = FAISS.load_local(VECTOR_DB_PATH, embeddings, allow_dangerous_deserialization=True)
            vector_db.add_documents(documents)
            print_info("Yeni dökümanlar mevcut veritabanına eklendi.")
        except Exception as e:
            print_info(f"Mevcut veritabanı yüklenemedi ({e}), yenisi oluşturuluyor...")
            vector_db = FAISS.from_documents(documents, embeddings)
    else:
        print_info("Yeni vektör veritabanı oluşturuluyor...")
        vector_db = FAISS.from_documents(documents, embeddings)
    
    vector_db.save_local(VECTOR_DB_PATH)
    print_info(f"Vektör veritabanı kaydedildi: {VECTOR_DB_PATH}")
    return vector_db

def load_vector_db():
    """Kaydedilmiş vektör veritabanını yükler."""
    if not os.path.exists(VECTOR_DB_PATH):
        return None
    
    embeddings = get_embeddings()
    return FAISS.load_local(VECTOR_DB_PATH, embeddings, allow_dangerous_deserialization=True)
