import streamlit as st
from rag_chain import ask_question
from indexing import builder_index

st.title("YOUTUBE RAG CHATBOT")

url = st.text_input("ENTER YOUTUBE URL")
language = st.selectbox("Select Video Language", ["en", "hi"])

if st.button("Load Video"):
    try:
        builder_index(url, language)
        st.success("Video loaded successfully!")
    except Exception as e:
        st.error(f"Error: {e}")

question = st.text_input("Ask a question about the video")

if st.button("Get Answer"):
    answer = ask_question(question)
    st.write(answer)