# AI Document Search

A lightweight document retrieval application built with Python, Streamlit and scikit-learn.

[🚀 Live Demo](https://ai-document-search-rdg3.onrender.com)

## Demo
![Document search demonstration](demo.png)

## Features
- Upload PDF and TXT documents
- Search across multiple files
- Rank relevant passages using similarity scores
- Display source filenames and PDF page numbers
- Run locally without paid APIs

## How It Works
The application divides documents into overlapping passages, converts them into TF-IDF vectors, and ranks them using cosine similarity.

## Installation

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

## Example
Search for `machine learning` using the built-in demo documents, or upload your own files.

## Limitations
This version uses word-based retrieval, not a generative language model. Scanned PDFs require OCR before searching.

## Future Improvements
- Multilingual semantic search
- Retrieval-augmented question answering
- Retrieval accuracy evaluation
