def build_prompt(context, question):
    return f"""
You are an enterprise assistant.
Answer the question strictly using the context below.

Context:
{context}

Question:
{question}

If the answer is not present in the context,
respond with "Answer not found in the knowledge base."
"""
