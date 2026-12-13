import os
import tempfile
import streamlit as st
from src.chatbot import RAGChatbot

st.set_page_config(
    page_title="RAG Dataset Chatbot",
    page_icon="🎓",
    layout="centered",
)

st.title("🎓 RAG-Based Dataset Chatbot")
st.caption(
    "Ask questions strictly grounded in the supplied dataset. "
    "Unsupported questions will be refused."
)

# Sidebar settings & optional bonus features
with st.sidebar:
    st.header("Settings & Dataset")
    uploaded_file = st.file_uploader(
        "Upload Custom Dataset (CSV/JSON)", type=["csv", "json"]
    )
    
    model_choice = st.selectbox(
        "Groq LLM Model",
        ["openai/gpt-oss-120b", "openai/gpt-oss-20b"],
    )
    threshold = st.slider(
        "Similarity Threshold",
        min_value=0.10,
        max_value=0.90,
        value=0.35,
        step=0.05,
    )

    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Determine active dataset path
dataset_path = "data/college_faq.csv"
if uploaded_file is not None:
    suffix = os.path.splitext(uploaded_file.name)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.getvalue())
        dataset_path = tmp.name


@st.cache_resource
def load_chatbot(path: str, model: str, thresh: float):
    return RAGChatbot(
        dataset_path=path,
        model_name=model,
        similarity_threshold=thresh,
    )


try:
    chatbot = load_chatbot(dataset_path, model_choice, threshold)
except Exception as e:
    st.error(f"Initialization Error: {e}")
    st.stop()

# Initialize session conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("View Retrieved Dataset Sources"):
                for src in msg["sources"]:
                    st.markdown(
                        f"**Record {src['doc_id'] + 1}** "
                        f"(Similarity: `{src['score']}`)"
                    )
                    st.info(src["text"])

# Handle new user input
if prompt := st.chat_input("Ask a question about the dataset..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching dataset and generating answer..."):
            try:
                result = chatbot.ask(prompt)
            except Exception as e:
                result = {
                    "answer": f"Something went wrong: {e}",
                    "sources": [],
                }
            answer = result["answer"]
            sources = result["sources"]

            st.markdown(answer)
            if sources:
                with st.expander("View Retrieved Dataset Sources"):
                    for src in sources:
                        st.markdown(
                            f"**Record {src['doc_id'] + 1}** "
                            f"(Similarity: `{src['score']}`)"
                        )
                        st.info(src["text"])

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources,
    })