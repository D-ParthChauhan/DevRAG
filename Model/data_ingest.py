import os
import shutil
import glob
import json
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
# from langchain.docstore.document import Document
import config

def create_knowledge_base():
    source_dir = config.DOCS_PATH
    
    if not os.path.exists(source_dir):
        os.makedirs("knowledge_base")
        print(f"made directory {source_dir} add files here to get started")
        return
    print(f"files found in {source_dir} .. loading..")
    loader = DirectoryLoader(source_dir, glob="*.txt", loader_cls=TextLoader)
    raw_docs = loader.load()
    
    if not raw_docs:
        print("nothing found in source directory")
        return 
    print(f"{len(raw_docs)} files found ")
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )
    docs = text_splitter.split_documents(raw_docs)
    print(f"Split into {len(docs)} chunks \n Embedding ")
    
    embeddings = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL_NAME) #384 dimensions
    print(f"saving to ChromaDB- {config.DB_PATH} ")
    if os.path.exists(config.DB_PATH):
        shutil.rmtree(config.DB_PATH)
    vectorstore = Chroma.from_documents(
        documents=docs, 
        embedding=embeddings, 
        persist_directory=config.DB_PATH
    )
    
    json_ready_data = [
        {"text": d.page_content, "source": d.metadata['source']} 
        for d in docs
    ]
    
    import json
    if not os.path.exists(config.DATA_PATH):
        os.makedirs(config.DATA_PATH)
        
    with open(config.RAW_DATA_FILE, 'w') as f:
        json.dump(json_ready_data, f)
        
    print("Knowledge DB created and optimised")

if __name__ == "__main__":
    create_knowledge_base()
        