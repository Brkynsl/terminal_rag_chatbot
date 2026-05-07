import sys
try:
    import langchain
    print(f"LangChain location: {langchain.__file__}")
    print(f"LangChain version: {getattr(langchain, '__version__', 'unknown')}")
    print(f"LangChain dir: {dir(langchain)}")
except ImportError as e:
    print(f"LangChain import error: {e}")

try:
    import langchain.chains
    print("langchain.chains imported successfully")
except ImportError as e:
    print(f"langchain.chains import error: {e}")

try:
    from langchain.chains import RetrievalQA
    print("RetrievalQA imported successfully")
except ImportError as e:
    print(f"RetrievalQA import error: {e}")
