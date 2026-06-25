from langchain_community.document_loaders import YoutubeLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
load_dotenv(dotenv_path=r'C:\Users\SOHAIL\phase7-llm-apis\.env')
def builder_index(url, language="en"):
    loader = YoutubeLoader.from_youtube_url(url, language=[language])
    docs=loader.load()
    loader=YoutubeLoader.from_youtube_url("https://www.youtube.com/watch?v=jqT44-P6Guo")
    docs=loader.load()
    splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
    chunks=splitter.split_documents(docs)
    embedding=GoogleGenerativeAIEmbeddings(model='models/gemini-embedding-001')
    vector_store=FAISS.from_documents(chunks,embedding)
    vector_store.save_local('faiss_index')


