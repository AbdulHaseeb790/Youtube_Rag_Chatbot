# 🎬 YouTube RAG Chatbot

> Chat with any YouTube video using the power of RAG (Retrieval-Augmented Generation)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.3+-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![FAISS](https://img.shields.io/badge/FAISS-Vector_DB-009688?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-LLM-F55036?style=for-the-badge)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-Embeddings-4285F4?style=for-the-badge&logo=google&logoColor=white)

---

## 📌 About

**YouTube RAG Chatbot** is an AI-powered application that lets you paste any YouTube URL and have a real conversation with the video's content. It extracts the transcript, embeds it using Google Gemini, stores it in a FAISS vector database, and uses Groq's LLaMA 3.3 70B to answer your questions — accurately, without hallucinating.

---

## ✨ Features

- 🔗 **Paste any YouTube URL** — just drop the link and start asking questions
- 🌐 **Supports English and Hindi videos** — multilingual transcript extraction
- 🧠 **Google Gemini Embeddings** — semantic search over video content
- ⚡ **Groq LLM (llama-3.3-70b)** — fast, accurate answers grounded in the video
- 🛡️ **Hallucination prevention prompt** — model only answers from the transcript
- 🎨 **Clean Streamlit UI** — simple and easy to use

---

## 🗂️ Project Structure

```
youtube-rag-chatbot/
│
├── indexing.py        # Loads transcript, splits text, embeds with Gemini, saves to FAISS
├── rag_chain.py       # Loads FAISS index, builds retrieval chain, exposes ask_question()
├── app.py             # Streamlit frontend — user interface
├── requirements.txt   # All dependencies
└── .env               # API keys (not committed to Git)
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| 🐍 Language | Python 3.10+ |
| 🔗 RAG Framework | LangChain |
| 🗄️ Vector Database | FAISS |
| 🧬 Embeddings | Google Gemini (`gemini-embedding-001`) |
| 🤖 LLM | Groq — `llama-3.3-70b-versatile` |
| 🎨 Frontend | Streamlit |
| 📄 Transcript | YouTube Transcript API |

---

## ⚙️ How It Works

```
YouTube URL
    │
    ▼
Extract Transcript (YouTubeTranscriptApi)
    │
    ▼
Split into Chunks (RecursiveCharacterTextSplitter)
    │
    ▼
Embed with Google Gemini → Store in FAISS
    │
    ▼
User asks a question
    │
    ▼
Semantic Search over FAISS
    │
    ▼
Groq LLM answers from retrieved context
```

---
sorry guys
⚠️ Note: Due to YouTube's IP restrictions on cloud servers, 
this app works best when run locally. Clone the repo and run 
streamlit run app.py on your machine.










## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/AbdulHaseeb790/youtube-rag-chatbot.git
cd youtube-rag-chatbot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Run the App

```bash
streamlit run app.py
```

---



## 📋 Requirements

```
langchain
langchain-groq
langchain-google-genai
langchain-community
faiss-cpu
youtube-transcript-api
streamlit
python-dotenv
```

---



---

## 👨‍💻 Author

**Abdul Haseeb**
Software Engineering Student @ MUET (Mehran University of Engineering and Technology)

[![GitHub](https://img.shields.io/badge/GitHub-AbdulHaseeb790-181717?style=flat&logo=github)](https://github.com/AbdulHaseeb790)
[![HuggingFace](https://img.shields.io/badge/HuggingFace-Haseebaidev-FFD21E?style=flat&logo=huggingface&logoColor=black)](https://huggingface.co/Haseebaidev)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<p align="center">Built with ❤️ using LangChain, FAISS, and Groq</p>
