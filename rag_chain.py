import os
import streamlit as st
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv(dotenv_path='../../.env')

if hasattr(st, 'secrets') and 'GOOGLE_API_KEY' in st.secrets:
    os.environ['GOOGLE_API_KEY'] = st.secrets['GOOGLE_API_KEY']
    os.environ['GROQ_API_KEY'] = st.secrets['GROQ_API_KEY']

embedding = GoogleGenerativeAIEmbeddings(model='models/gemini-embedding-001')

prompt = ChatPromptTemplate.from_template("""
You are an assistant. Answer the question based ONLY on the provided context.
If the answer is not in the context, say "I don't know".
                                          
Context: {context}
Question: {question}
""")

llm = ChatGroq(model='llama-3.3-70b-versatile')
chain = prompt | llm | StrOutputParser()

def ask_question(question):
    vector_store = FAISS.load_local('faiss_index', embedding, allow_dangerous_deserialization=True)
    retriever = vector_store.as_retriever()
    context = retriever.invoke(question)
    response = chain.invoke({"context": context, "question": question})
    return response
