import os
import sys
from rich.prompt import Prompt
from src.utils import print_welcome, print_user, print_bot, print_context, print_info, print_error, console
from src.ingest import process_data_directory, split_documents, load_from_web
from src.vectorstore import create_vector_db, load_vector_db
from src.rag import create_rag_chain, ask_question
from src.evaluation import run_evaluation

def main():
    print_welcome()
    
    vector_db = load_vector_db()
    
    if not vector_db:
        print_info("Vektör veritabanı bulunamadı. Lütfen önce veri yükleyin.")
    else:
        print_info("Vektör veritabanı yüklendi.")

    qa_chain = None
    if vector_db:
        qa_chain = create_rag_chain(vector_db)

    while True:
        choice = Prompt.ask(
            "\n[bold]Ne yapmak istersiniz?[/bold]",
            choices=["chat", "ingest", "eval", "exit"],
            default="chat"
        )

        if choice == "exit":
            console.print("[bold red]Çıkış yapılıyor...[/bold red]")
            break
            
        elif choice == "ingest":
            ingest_type = Prompt.ask("Kaynak tipi?", choices=["local", "web"], default="local")
            
            docs = []
            if ingest_type == "local":
                data_dir = Prompt.ask("Veri klasörü yolu", default="data")
                docs = process_data_directory(data_dir)
            else:
                url = Prompt.ask("Web Sitesi URL")
                docs = load_from_web([url])
                
            if docs:
                chunks = split_documents(docs)
                print_info(f"{len(docs)} belge, {len(chunks)} parçaya bölündü.")
                vector_db = create_vector_db(chunks)
                qa_chain = create_rag_chain(vector_db)
            else:
                print_error("Hiç veri yüklenemedi.")

        elif choice == "chat":
            if not qa_chain:
                print_error("Önce veri yüklemeniz (ingest) gerekiyor!")
                continue
            
            print_info("Sohbet modu. Çıkmak için 'q' yazın.")
            while True:
                query = text = Prompt.ask("[bold green]Soru[/bold green]")
                if query.lower() == 'q':
                    break
                
                print_info("Düşünüyor...")
                response = ask_question(qa_chain, query)
                
                if response:
                    print_bot(response['result'])
                    print_info("\nİlgili Kaynaklar:")
                    for doc in response['source_documents']:
                        source = doc.metadata.get('source', 'Bilinmiyor')
                        print_context(source, doc.page_content)

        elif choice == "eval":
            if not qa_chain:
                print_error("Değerlendirme için aktif bir zincir gerekiyor.")
                continue
            
            q1 = Prompt.ask("Test Sorusu 1")
            q2 = Prompt.ask("Test Sorusu 2")
            questions = [q for q in [q1, q2] if q]
            
            if questions:
                run_evaluation(qa_chain, questions)
            else:
                print_error("Soru girilmedi.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[bold red]İşlem durduruldu.[/bold red]")
        sys.exit(0)
