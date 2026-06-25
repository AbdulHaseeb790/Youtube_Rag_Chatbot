from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv(dotenv_path=r'C:\Users\SOHAIL\phase7-llm-apis\.env')
embedding=GoogleGenerativeAIEmbeddings(model='models/gemini-embedding-001')
vector_store=FAISS.load_local('faiss_index',embedding,allow_dangerous_deserialization=True)
retriever=vector_store.as_retriever()
prompt=ChatPromptTemplate.from_template("""
you are an assistant. Answer only the question based on only the provided context.
if the answer not   in the context ,"say i dont know"
context:{context}
Question:{question} 
"""

)
llm=ChatGroq(model='llama-3.3-70b-versatile')
chain=prompt|llm|StrOutputParser()
def ask_question(question):
    context=retriever.invoke(question)
    response=chain.invoke({"context":context,"question":question})
    return response



