# RAG-Based Dataset Chatbot

## About the Project

This project is a simple chatbot built using Retrieval-Augmented Generation (RAG). It allows users to ask questions about information stored in a CSV or JSON dataset.

Instead of relying on general internet knowledge, the chatbot searches the uploaded dataset and uses the relevant information to generate answers.

If the requested information is not available in the dataset, the chatbot clearly informs the user rather than making up an answer.

The included College FAQ dataset is only for demonstration purposes and does not represent official college information.

## Features

- Answers questions using information from CSV and JSON files.
- Finds relevant records even when questions are phrased differently.
- Uses similarity scores to identify relevant information.
- Avoids generating answers when relevant information is not available.
- Displays the retrieved records along with their similarity scores.
- Supports uploading custom CSV and JSON datasets.
- Provides a chat interface with conversation history.
- Allows users to clear the chat and select an LLM model.

## How It Works

The chatbot follows a simple RAG workflow:

```text
User Question
     ↓
Generate Embedding
     ↓
Search Using FAISS
     ↓
Retrieve Top 3 Records
     ↓
Send Context to LLM
     ↓
Generate Answer
```

The LLM generates its response using the retrieved dataset records. A similarity threshold is also used to avoid answering unrelated questions.

## Technology Stack

| Purpose | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Search | FAISS |
| LLM API | Groq API |
| LLM Model | openai/gpt-oss-120b |
| Frontend | Streamlit |

## Getting Started

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```powershell
git clone https://github.com/dkreddy2025/rag-dataset-chatbot.git
cd rag-dataset-chatbot
```

### 2. Create a Virtual Environment

```powershell
python -m venv venv
```

### 3. Activate the Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure the API Key

Create a `.env` file in the project directory and add your Groq API key:

```env
GROQ_API_KEY=your_key_here
```

### 6. Run the Application

```powershell
streamlit run app.py
```

Once the application starts, open the following URL in your browser:

http://localhost:8501

## Sample Questions

The following questions can be used to test the chatbot with the included College FAQ dataset.

| Question | Expected Result |
|---|---|
| What is the admission eligibility for B.Tech Computer Science? | Retrieves the relevant admission information. |
| What is the hostel fee? | Returns INR 75,000 per year for domestic students. |
| Does the institution help students find jobs? | Provides information about placement support. |
| What is the hostel fee for international students? | Returns the fallback response if the information is unavailable. |
| What is the weather today? | Returns the fallback response because it is unrelated to the dataset. |

**Fallback Response:**

"I could not find this information in the provided dataset."

## Project Structure

```text
rag-dataset-chatbot/
│
├── data/
│   └── college_faq.csv
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm.py
│   └── chatbot.py
│
├── screenshots/
│
├── app.py
├── requirements.txt
├── test_report.md
└── README.md
```

## Testing

The chatbot was tested with different types of questions, including relevant questions, paraphrased questions, and questions whose answers were not available in the dataset.

For detailed test cases and results, refer to `test_report.md`.

Screenshots of the application are available in the `screenshots/` folder.

## Future Improvements

- Support for additional file formats.
- Better document retrieval and ranking.
- Improved handling of complex questions.
- Support for larger datasets.
- More LLM model options.

---

**Note:** This project was developed as a hands-on implementation of Retrieval-Augmented Generation, semantic search, vector databases, and LLM integration using Python.
