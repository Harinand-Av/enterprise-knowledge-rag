# Enterprise Knowledge-Base RAG Assistant

An Enterprise-style Knowledge Assistant built using Retrieval-Augmented Generation (RAG) to answer employee questions strictly from internal company documents such as HR policies, IT rules, and FAQs.

---

## Problem Statement

In organizations, important information is distributed across multiple internal PDF documents. Employees often:

- Spend time searching documents manually
- Ask repetitive questions to HR or IT teams
- Face delays in getting simple information

This leads to reduced productivity and increased operational overhead.

---

## Solution

This project provides an AI-powered assistant that:

- Reads internal company documents (PDFs)
- Understands natural language questions
- Retrieves the most relevant document sections
- Answers strictly using company-approved data

The system follows a **Retrieval-Augmented Generation (RAG)** approach to avoid hallucinations and ensure accurate responses.

---

## System Architecture

PDF Documents
↓
Text Extraction
↓
Text Chunking
↓
Text Embeddings (SentenceTransformer)
↓
FAISS Vector Store
↓
Relevant Chunk Retrieval
↓
Prompt Construction
↓
Response to User


---

## Technology Stack

**Backend**
- Python
- Flask

**Machine Learning**
- Sentence Transformers
- FAISS (Facebook AI Similarity Search)

**Frontend**
- HTML
- CSS
- JavaScript (Fetch API)

---

## Key Features

- PDF-based knowledge ingestion
- Semantic search using embeddings
- Fast similarity search with FAISS
- Hallucination-free responses using RAG
- Simple and clean web interface
- Modular and scalable architecture

---


### Activate Virtual Environment

**Windows**
```bash
venv\Scripts\activate

**Mac / Linux**
source venv/bin/activate





