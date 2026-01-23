import json
import config
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_classic.docstore.document import Document
from langchain_classic.chains import create_history_aware_retriever, create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# from langchain_community.llms import Ollama
from langchain_google_genai import ChatGoogleGenerativeAI

def load_rag_chain():
    print("loading RAG model ")
    embeddings = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL_NAME)

    vectorstore = Chroma(
        persist_directory=config.DB_PATH, 
        embedding_function=embeddings
    )
    vector_retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    with open(config.RAW_DATA_FILE, 'r') as f:
        raw_data = json.load(f)
    docs = [Document(page_content=d["text"], metadata={"source": d["source"]}) for d in raw_data]
    bm25_retriever = BM25Retriever.from_documents(docs)
    bm25_retriever.k = 3

    ensemble_retriever = EnsembleRetriever(
        retrievers=[bm25_retriever, vector_retriever],
        weights=[config.BM25_WEIGHT, config.VECTOR_WEIGHT]
    )

    if config.USE_GEMINI:
        print(f"using Google Gemini ({config.GEMINI_MODEL})..")
        llm = ChatGoogleGenerativeAI(
            model=config.GEMINI_MODEL,
            google_api_key=config.GOOGLE_API_KEY,
            temperature=0.3
        )
    else:
        print(f"using Hosted Ollama ({config.OLLAMA_MODEL}).")
        llm = Ollama(
            base_url=config.OLLAMA_BASE_URL, 
            model=config.OLLAMA_MODEL
        )
        
        
    
    contextualize_q_system_prompt = """Given a chat history and the latest user question 
    which might reference context in the chat history, formulate a standalone question 
    which can be understood without the chat history. Do NOT answer the question, 
    just reformulate it if needed and otherwise return it as is."""

    contextualize_q_prompt = ChatPromptTemplate.from_messages([
        ("system", contextualize_q_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])

    history_aware_retriever = create_history_aware_retriever(
        llm, ensemble_retriever, contextualize_q_prompt
    )

    qa_system_prompt = """You are an intelligent assistant for IIT Bombay (Insti) students.
    Use the following pieces of retrieved context to answer the question.
    If you don't know the answer, say that you don't know. 
    ALWAYS cite sources provided in the context e.g. (Source: XYZ).

    Context: {context}"""

    qa_prompt = ChatPromptTemplate.from_messages([
        ("system", qa_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])
    question_answer_chain = create_stuff_documents_chain(llm, qa_prompt)
    
    
    rag_chain = create_retrieval_chain(history_aware_retriever, question_answer_chain)

    print("RAG Engine Runnnig.....")
    return rag_chain