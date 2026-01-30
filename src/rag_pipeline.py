from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="microsoft/phi-2",
    max_new_tokens=150,
    temperature=0.2,
    top_p=0.9,
    repetition_penalty=1.2,
    do_sample=True
)

def build_prompt(context, question):
    return f"""
Answer the question using only the information from the context.
If the answer is not stated, say you do not know.

Context:
{context}

Question:
{question}

Answer:
"""

def retrieve_context(vectorstore, query, k=3):
    docs = vectorstore.similarity_search(query, k=8)
    
    docs = sorted(docs, key=lambda d: len(d.page_content))[:k]

    return "\n\n".join([doc.page_content for doc in docs])


def answer_question(vectorstore, question):
    context = retrieve_context(vectorstore, question)
    prompt = build_prompt(context, question)
    response = generator(prompt)
    return response[0]["generated_text"].strip()

