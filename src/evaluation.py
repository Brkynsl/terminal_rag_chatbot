from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall,
)
from .rag import get_llm
from .vectorstore import get_embeddings
 # RAGAS kendi içinde LLM ve Embedding kullanır
import pandas as pd
from .utils import print_info, print_error, console

def run_evaluation(qa_chain, test_questions, ground_truths=None):
    """RAGAS kullanarak sistemi değerlendirir."""
    
    print_info("Değerlendirme veri seti hazırlanıyor...")
    
    answers = []
    contexts = []
    
    for question in test_questions:
        result = qa_chain.invoke({"query": question})
        answers.append(result['result'])
        # Source documents'dan contentleri al
        docs = [doc.page_content for doc in result['source_documents']]
        contexts.append(docs)

    data = {
        "question": test_questions,
        "answer": answers,
        "contexts": contexts,
    }
    
    if ground_truths:
        data["ground_truth"] = ground_truths

    dataset = Dataset.from_dict(data)
    
    print_info("RAGAS değerlendirmesi başlatılıyor (Bu işlem zaman alabilir)...")
    
    # RAGAS değerlendirmesi için LLM ve Embedding modellerini tanımlayalım
    eval_llm = get_llm()
    eval_embeddings = get_embeddings()

    try:
        results = evaluate(
            dataset=dataset,
            metrics=[
                faithfulness,
                answer_relevancy,
                context_precision,
                # context_recall # Ground truth gerektirir
            ],
            llm=eval_llm,
            embeddings=eval_embeddings
        )
        
        console.print("\n[bold]Değerlendirme Sonuçları:[/bold]")
        console.print(results)
        
        df = results.to_pandas()
        df.to_csv("ragas_results.csv", index=False)
        print_info("Sonuçlar 'ragas_results.csv' dosyasına kaydedildi.")
        
    except Exception as e:
        print_error(f"Değerlendirme sırasında hata: {e}")
