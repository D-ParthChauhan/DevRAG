import sys
from rag_engine import load_rag_chain
from langchain_core.messages import HumanMessage, AIMessage

def main():
    try:
        chain = load_rag_chain()
    except Exception as e:
        print(f"Error loading chain: {e}")
        sys.exit(1)

    print("\n" + "="*40)
    print("Insti-BOT Readyy..")
    print("="*40)
    print("Type 'exit' or 'q' to quit.\n")
    chat_history = []
    while True:
        query = input("User: ")
        if query.lower() in ['exit', 'q', 'quit']:
            print("exiting..")
            break
        
        if not query.strip():
            continue

        print("Thinking..", end="", flush=True)
        try:
            result = chain.invoke({
                "input": query, 
                "chat_history": chat_history
            })
            response_text = result['answer']
            print(f"\rBot: {response_text}\n")
            chat_history.append(HumanMessage(content=query))
            chat_history.append(AIMessage(content=response_text))
            
        except Exception as e:
            print(f"\r Error-- {e}\n")

if __name__ == "__main__":
    main()