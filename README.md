## Document Ingestion & Semantic Retrieval

- Implemented the retrieval layer of a Retrieval-Augmented Generation (RAG) system. 
- Academic documents were loaded, chunked with overlap, embedded using sentence-transformer models, and indexed in a FAISS vector database to enable efficient semantic similarity-based retrieval.

## Grounded Answer Generation (RAG Core)

### Answer Generation and Grounding

- Integrated an open-source, instruction-tuned language model to generate natural language answers from retrieved document context.
- Retrieved document chunks are merged into a structured prompt to provide sufficient and coherent context for generation.
- Prompt design explicitly constrains the model to answer only using retrieved information, significantly reducing hallucinations and unsupported claims.
- The system is designed to return an explicit “I don’t know based on the given documents” response when relevant information is absent.
- This approach improves factual reliability and interpretability of responses compared to standalone language model generation.

## Interactive RAG Application

- Developed a Streamlit-based interface allowing users to upload documents and query them using a Retrieval-Augmented Generation pipeline. 
- The application integrates semantic retrieval with open-source language models to produce document-grounded answers, demonstrating end-to-end RAG system design. 
- Latency considerations and model tradeoffs are discussed for production deployment.
- The interface serves as a functional prototype for document-level question answering systems used in research and enterprise knowledge management.

## Limitations and Future Improvements

- Due to CPU-based inference and fully open-source models, response latency can be high for long documents.
- Answer quality depends on the generator model; instruction-tuned models significantly improve performance.
- In production, GPU acceleration, smaller context windows, and caching strategies would be used to improve responsiveness.

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Start the application:
   streamlit run app.py

3. Upload a PDF and ask questions grounded in the document.
