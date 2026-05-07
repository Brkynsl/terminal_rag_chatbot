# Terminal RAG Chatbot

Terminal tabanlı, Retrieval-Augmented Generation (RAG) teknolojisini kullanan, zengin özelliklere sahip bir sohbet asistanıdır. Kendi belgelerinizle (yerel dosyalar) veya web siteleriyle eğiterek, belgelerinize dayalı sorular sorabilir ve cevaplar alabilirsiniz.

## Özellikler

- **Çoklu Veri Kaynağı Desteği:**
  - Yerel Dosyalar: PDF, Word (docx), Excel (xlsx) ve metin belgeleri.
  - Web: URL üzerinden web sitelerindeki içerikleri çekme yeteneği.
- **RAG Mimarisi:** Belgelerinizi parçalara ayırır (chunking), vektörel hale getirir (embedding) ve FAISS ile yerel vektör veritabanında saklar.
- **Terminal UI:** `rich` kütüphanesi ile renklendirilmiş, kullanıcı dostu bir terminal arayüzü sunar.
- **Esnek LLM Desteği:** LangChain kullanarak hem **Groq** (Llama3) hem de **OpenAI** modellerini destekler. Varsayılan olarak Groq kullanılır.
- **Değerlendirme (Evaluation):** RAGAS kütüphanesi yardımıyla verdiğiniz cevapların doğruluğunu test edip değerlendirebilirsiniz.

## Kullanılan Teknolojiler

- [LangChain](https://python.langchain.com/): LLM orkestrasyonu ve RAG pipeline'ı.
- [Groq](https://groq.com/): Hızlı ve verimli açık kaynak model çıkarımı (Llama 3 70B).
- [OpenAI](https://openai.com/): Alternatif LLM sağlayıcısı.
- [HuggingFace Embeddings](https://huggingface.co/): Yerel ve ücretsiz embedding çözümleri (Varsayılan: `BAAI/bge-m3`).
- [FAISS](https://github.com/facebookresearch/faiss): Vektör veritabanı.
- [Rich](https://github.com/Textualize/rich): Terminal arayüzü ve renklendirme.
- [Ragas](https://github.com/explodinggradients/ragas): RAG değerlendirmesi.

## Kurulum

1. Depoyu klonlayın:
```bash
git clone <repo_url>
cd terminal_rag_chatbot
```

2. Sanal ortam (virtual environment) oluşturun ve aktif edin:
```bash
python -m venv venv
# Windows için:
venv\Scripts\activate
# Linux/Mac için:
source venv/bin/activate
```

3. Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

4. Çevre değişkenlerini ayarlayın:
Proje dizininde bir `.env` dosyası oluşturun ve aşağıdaki API anahtarlarını ekleyin:
```env
OPENAI_API_KEY=your_openai_api_key
GROQ_API_KEY=your_groq_api_key
```

## Kullanım

Uygulamayı başlatmak için:
```bash
python main.py
```

Başlattığınızda aşağıdaki seçenekler karşınıza çıkacaktır:
- **ingest:** Veri yükleme modudur. Yerel klasörünüzdeki dosyaları veya bir URL'yi veritabanına ekleyebilirsiniz.
- **chat:** RAG destekli sohbet modudur. Veritabanına yüklediğiniz bilgiler üzerinden chatbot ile konuşabilirsiniz. Bot ayrıca yanıtın kaynağını da size sunar.
- **eval:** Sistem başarımını değerlendirmek için kullanılır.
- **exit:** Uygulamadan çıkış yapar.

## Proje Yapısı

- `main.py`: Uygulamanın giriş noktası.
- `src/config.py`: LLM, model ve uygulama ayarlarının bulunduğu dosya.
- `src/ingest.py`: Veri okuma ve parçalama (chunking) işlemleri.
- `src/vectorstore.py`: FAISS vektör veritabanının oluşturulması ve yüklenmesi.
- `src/rag.py`: LangChain RetrievalQA zincirinin oluşturulduğu yer.
- `src/evaluation.py`: RAGAS ile değerlendirme fonksiyonları.
- `src/utils.py`: Terminal çıktılarını formatlayan yardımcı fonksiyonlar.
