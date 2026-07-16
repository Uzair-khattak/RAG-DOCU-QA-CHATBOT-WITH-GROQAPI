import streamlit as st
import os
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFDirectoryLoader

# Load Environment Variables

load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

groq_api_key = os.getenv("GROQ_API_KEY")
# LLM
llm = ChatGroq(
    groq_api_key=groq_api_key,
    model_name="llama-3.3-70b-versatile"
)
# Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            Answer the question based only on the provided context.

            Please provide the most accurate response based on the question.

            <context>
            {context}
            </context>
            """
        ),
        (
            "human",
            "{input}"
        )
    ]
)

# Create Vector Embeddings
def create_vectors_embeddings():
    if "vectors" not in st.session_state:
        st.session_state.embeddings = OpenAIEmbeddings()
        st.session_state.loader = PyPDFDirectoryLoader("research_papers")
        st.session_state.docs = st.session_state.loader.load()
        st.write("Documents Loaded :", len(st.session_state.docs))
        if len(st.session_state.docs) == 0:
            st.error("No PDF files found inside research_papers folder.")
            st.stop()
        st.session_state.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        st.session_state.final_document = (
            st.session_state.text_splitter.split_documents(
                st.session_state.docs[:50]
            )
        )
        st.write("Chunks Created :", len(st.session_state.final_document))
        if len(st.session_state.final_document) == 0:
            st.error("No document chunks were created.")
            st.stop()
        st.session_state.vectors = FAISS.from_documents(
            st.session_state.final_document,
            st.session_state.embeddings
        )
# Streamlit UI
st.title("RAG Document Q&A With Groq and Llama3")
user_prompt = st.text_input(
    "Enter Your Query From The Research Papers"
)
if st.button("Document Embedding"):
    create_vectors_embeddings()
    st.success("Vector Database is Ready.")
# Question Answering
if user_prompt:
    if "vectors" not in st.session_state:
        st.warning("Please click 'Document Embedding' first.")
        st.stop()
    document_chain = create_stuff_documents_chain(
        llm,
        prompt
    )
    retriever = st.session_state.vectors.as_retriever()
    retrieval_chain = create_retrieval_chain(
        retriever,
        document_chain
    )
    start = time.process_time()
    response = retrieval_chain.invoke(
        {
            "input": user_prompt
        }
    )
    st.write(
        f"Response Time : {time.process_time() - start:.2f} seconds"
    )
    st.write(response["answer"])
    with st.expander("Document Similarity Search"):
        for i, doc in enumerate(response["context"]):

            st.write(doc.page_content)
            st.write("--------------------------------------------")