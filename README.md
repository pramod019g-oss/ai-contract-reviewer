# 📜 AI Contract Reviewer

AI-powered contract analysis tool that reviews legal documents and identifies risks, key clauses, and recommendations using GPT-4.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red)

## 🚀 Features

- 📄 Upload PDF or TXT contracts
- ⚖️ Multiple review focus options (Risk, Payment Terms, Liability, etc.)
- 🔴 Red flag detection with severity levels (High / Medium / Low)
- 📊 Risk score, clause count, and red flag metrics
- 💡 Actionable recommendations
- 📋 Full structured analysis

## 🧠 What You Learn

| Topic | Concept |
|-------|---------|
| Structured Outputs | Getting JSON from GPT-4 |
| Document Understanding | Contract clause extraction |
| Prompt Engineering | Domain-specific legal prompts |
| PDF Parsing | PyPDF2 text extraction |

## ⚙️ Setup

```bash
git clone https://github.com/pramod019g-oss/ai-contract-reviewer.git
cd ai-contract-reviewer
pip install -r requirements.txt
cp .env.example .env
# Add your OpenAI API key to .env
streamlit run app.py
```

## 📁 Project Structure

```
ai-contract-reviewer/
├── app.py          # Streamlit UI
├── reviewer.py     # GPT-4 contract analysis logic
├── requirements.txt
├── .env.example
└── README.md
```

## 🗺️ Part of 30 AI Projects Series

**Project 6/30** in the [AI Engineer Projects](https://github.com/pramod019g-oss) series.

| # | Project | Topic |
|---|---------|-------|
| 01 | [Resume Analyzer](https://github.com/pramod019g-oss/resume-analyzer) | Prompt engineering |
| 02 | [YouTube Summarizer](https://github.com/pramod019g-oss/youtube-summarizer) | Summarization |
| 03 | [PDF Chat RAG](https://github.com/pramod019g-oss/pdf-chat-rag) | Basic RAG |
| 04 | [Multi-Doc RAG](https://github.com/pramod019g-oss/multi-doc-rag) | Multi-source RAG |
| 05 | [Hybrid Search](https://github.com/pramod019g-oss/hybrid-search) | BM25 + Vector |
| 06 | AI Contract Reviewer ← you are here | Document understanding |
