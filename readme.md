1. Prerequisites
Python 3.9+

Ollama installed and running (if using local mode).

2. Installation
Clone the repository and install dependencies:

Bash

git clone https://github.com/D-ParthChauhan/insti-bot-rag.git
cd insti-bot-rag
pip install -r requirements.txt
3. Configure the Bot (config.py)
Open config.py to choose your model:

Python

# To use the Hosted/Local Ollama Server
USE_GEMINI = False
OLLAMA_BASE_URL = "http://localhost:11434"

# To use Google Gemini (Faster/Smarter Fallback)
USE_GEMINI = True
GOOGLE_API_KEY = "your_api_key_here"
4. Build the Brain (Ingestion)
Place your text data (e.g., rules.txt, mess_menu.txt) inside the source_docs/ folder. Then run:

Bash

python data_ingest.py
Output: Knowledge Base Created 

5. Run the Bot
Start the interactive chat session:

Bash

python main.py
Testing Strategies
To verify the robustness of the pipeline, try these query types:

Acronym Test (Hybrid Search):

Query: "What is the menu for H5?"

Why it works: BM25 catches "H5" even if the vector model is unsure.

Context Test (Memory):

Query 1: "Who is the General Secretary?"

Query 2: "What is his email?"

Why it works: The HistoryAwareRetriever rewrites Q2 to "What is the General Secretary's email?" before searching.

Future Improvements
Multi-Modal RAG: Add support for ingesting PDFs containing images/tables (e.g., Time Tables).

Graph RAG: Implement a Knowledge Graph to better map relationships between Professors, Courses, and Departments.

Web Search Fallback: If the answer isn't in the docs, fallback to a controlled Google Search.

 Author
Parth Chauhan

GitHub: D-ParthChauhan

Email: chauhanparth152@gmail.com