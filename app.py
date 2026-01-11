import os
from flask import Flask, request, jsonify, render_template

from ingestion.pdf_parser import extract_text_from_pdf
from chunking.chunk_text import chunk_text
from embeddings.embedder import embed_texts
from vector_store.faiss_index import FAISSIndex
from retriever.search import retrieve_chunks
from llm.prompt import build_prompt
from llm.llm import generate_answer
from datetime import datetime



app = Flask(__name__)

DOCUMENT_FOLDER = "data/documents"

# =========================
# LOAD & PROCESS DOCUMENTS
# =========================
all_chunks = []
document_metadata = []


for file in os.listdir(DOCUMENT_FOLDER):
    if file.endswith(".pdf"):
        file_path = os.path.join(DOCUMENT_FOLDER, file)
        try:
            text = extract_text_from_pdf(file_path)
            chunks = chunk_text(text)
            all_chunks.extend(chunks)

            document_metadata.append({
                "name": file,
                "chunks": len(chunks),
                "indexed_on": datetime.fromtimestamp(
                    os.path.getmtime(file_path)
                ).strftime("%Y-%m-%d %H:%M"),
                "status": "Indexed"
            })

        except Exception as e:
            document_metadata.append({
                "name": file,
                "chunks": 0,
                "indexed_on": "N/A",
                "status": "Failed"
            })


embeddings = embed_texts(all_chunks)
faiss_index = FAISSIndex(embeddings.shape[1])
faiss_index.add_embeddings(embeddings, all_chunks)

# =========================
# FRONTEND ROUTES
# =========================

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/chat")
def chat():
    return render_template("chat.html")

@app.route("/knowledge")
def knowledge():
    files = os.listdir(DOCUMENT_FOLDER)
    return render_template("knowledge.html", files=files)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/knowledge-data")
def knowledge_data():
    return jsonify(document_metadata)


# =========================
# API ROUTE (RAG CORE)
# =========================

@app.route("/ask", methods=["POST"])
def ask_question():
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({"error": "Question is required"}), 400

    query = data["question"]

    retrieved = retrieve_chunks(query, faiss_index)
    context = "\n".join(retrieved)

    # Combine retrieved chunks
    combined_context = " ".join(retrieved)

# Generate clean answer using LLM
    answer = generate_answer(combined_context, query)

    return jsonify({
    "question": query,
    "answer": answer,
    "source_context": retrieved
})


# =========================
# APP RUNNER
# =========================

if __name__ == "__main__":
    app.run(debug=True)
