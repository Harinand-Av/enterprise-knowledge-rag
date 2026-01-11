from transformers import pipeline

# Load lightweight QA model
qa_pipeline = pipeline(
    "question-answering",
    model="distilbert-base-cased-distilled-squad"
)

def generate_answer(context, question):
    """
    Extracts a precise answer from retrieved context
    """
    result = qa_pipeline(
        question=question,
        context=context
    )
    return result["answer"]
