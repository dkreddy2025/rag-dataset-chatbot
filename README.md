# CampusRAG — Dataset-Grounded Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with **Python, Pandas, Sentence Transformers, FAISS, Groq API, and Streamlit**. Answers user queries strictly from a supplied CSV or JSON dataset and refuses out-of-scope questions to prevent hallucinations.

## Project Structure
- `data/college_faq.csv` — 100-row College FAQ dataset
- `src/` — Modular RAG pipeline (`data_loader.py`, `preprocessing.py`, `embeddings.py`, `vector_store.py`, `retriever.py`, `llm.py`, `chatbot.py`)
- `app.py` — Streamlit web interface
- `test_report.md` — 10-case evaluation report

## Setup & Run
1. Activate virtual environment: `.\venv\Scripts\Activate.ps1`
2. Install dependencies: `pip install -r requirements.txt`
3. Add `GROQ_API_KEY=...` in `.env`
4. Launch UI: `streamlit run app.py`
