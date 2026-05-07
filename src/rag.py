from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from .config import (
    OPENAI_API_KEY, GROQ_API_KEY,
    OPENAI_MODEL, GROQ_MODEL, DEFAULT_LLM
)
from .utils import print_error, print_info

def get_llm():
    """Seçilen konfigürasyona göre LLM nesnesini döndürür."""
    if DEFAULT_LLM == "openai":
        if not OPENAI_API_KEY:
            print_error("OPENAI_API_KEY bulunamadı. Lütfen .env dosyasını kontrol edin.")
            return None
        return ChatOpenAI(model_name=OPENAI_MODEL, temperature=0, api_key=OPENAI_API_KEY)
    
    elif DEFAULT_LLM == "groq":
        if not GROQ_API_KEY:
            print_error("GROQ_API_KEY bulunamadı. Lütfen .env dosyasını kontrol edin.")
            return None
        return ChatGroq(model_name=GROQ_MODEL, temperature=0, api_key=GROQ_API_KEY)
    
    else:
        print_error(f"Geçersiz LLM seçimi: {DEFAULT_LLM}")
        return None

def create_rag_chain(vector_db):
    """RAG zincirini oluşturur."""
    llm = get_llm()
    if not llm:
        return None
    
    if not vector_db:
        print_error("Vektör veritabanı yüklenemediği için RAG zinciri oluşturulamıyor.")
        return None

    retriever = vector_db.as_retriever(search_kwargs={"k": 3})

    template = """
    Aşağıdaki bağlamı kullanarak soruyu cevapla. Cevabı bilmiyorsan "Bilmiyorum" de, uydurma.
    Mümkün olduğunca detaylı ve açıklayıcı ol. Türkçe cevap ver.
    
    Bağlam:
    {context}
    
    Soru:
    {question}
    
    Cevap:
    """
    
    prompt = PromptTemplate(
        template=template,
        input_variables=["context", "question"]
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={"prompt": prompt}
    )
    
    return qa_chain

def ask_question(qa_chain, query):
    """Zincire soru sorar ve cevabı döndürür."""
    try:
        result = qa_chain.invoke({"query": query})
        return result
    except Exception as e:
        print_error(f"Sorgu işlenirken hata oluştu: {e}")
        return None
