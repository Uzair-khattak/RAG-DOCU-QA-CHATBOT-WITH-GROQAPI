# 📚 RAG Document Q&A Chatbot with Groq and Llama 3

A Retrieval-Augmented Generation (RAG) based Question Answering chatbot built using LangChain, Groq LLM, OpenAI Embeddings, FAISS Vector Database, and Streamlit.

The application allows users to upload research papers in PDF format, generate vector embeddings, and ask natural language questions based on the uploaded documents.

---

## 🚀 Features

- Retrieval Augmented Generation (RAG)
- PDF Document Loading
- Automatic Text Chunking
- OpenAI Embeddings
- FAISS Vector Store
- Groq LLM Integration
- Streamlit User Interface
- Semantic Similarity Search
- Context Aware Question Answering

---

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- LangChain Community
- LangChain Groq
- LangChain OpenAI
- OpenAI Embeddings
- FAISS
- Groq API
- dotenv

---

## 📂 Project Structure

```
RAG-DOCU-QA-CHATBOT-WITH-GROQAPI
│
├── research_papers
│   ├── Attention.pdf
│   └── LLM.pdf
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env (Not Included)
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Uzair-khattak/RAG-DOCU-QA-CHATBOT-WITH-GROQAPI.git
```

Move into the project directory

```bash
cd RAG-DOCU-QA-CHATBOT-WITH-GROQAPI
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
OPENAI_API_KEY=YOUR_OPENAI_API_KEY
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 💡 Workflow

1. Load PDF research papers.
2. Split documents into chunks.
3. Generate embeddings using OpenAI.
4. Store embeddings in FAISS.
5. Retrieve relevant chunks.
6. Generate answers using Groq LLM.
7. Display retrieved context and response.

---

## 📸 Screenshots

Add screenshots of the application here.

Example

- Home Screen
- Vector Database Creation
- Question Answering
- Retrieved Context

---

## 🔮 Future Improvements

- Multiple PDF Upload Support
- Chat History
- Memory Integration
- Hybrid Search
- Citation Support
- Docker Deployment
- Cloud Deployment
- Local LLM Support using Ollama

---

## 👨‍💻 Author

Muhammad Uzair

BS Computer Science

Islamia College University Peshawar

---

## ⭐ If you found this project useful, consider giving it a Star.