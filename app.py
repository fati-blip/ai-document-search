import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI Document Search", page_icon="🔎")
st.title(" AI Document Search")
st.caption("Find relevant passages in your PDF and text documents.")

files = st.file_uploader(
    "Upload your documents",
    type=["pdf", "txt"],
    accept_multiple_files=True
)


def split_text(text, source):
    words = text.split()
    passages = []
    for start in range(0, len(words), 80):
        chunk = " ".join(words[start:start + 100])
        passages.append((source, chunk))
    return passages


passages = []

for file in files:
    try:
        if file.name.lower().endswith(".pdf"):
            reader = PdfReader(file)
            for number, page in enumerate(reader.pages, 1):
                text = page.extract_text() or ""
                passages.extend(split_text(text, f"{file.name} - page {number}"))
        else:
            text = file.getvalue().decode("utf-8", errors="replace")
            passages.extend(split_text(text, file.name))
    except Exception as error:
        st.error(f"Could not read {file.name}: {error}")

if not files:
    passages = [
        ("Demo 1", "Machine learning helps computers learn from data."),
        ("Demo 2", "Python is a programming language."),
        ("Demo 3", "Databases store and organize information.")
    ]
    st.info("Try the demo or upload your own files.")

query = st.text_input("What are you looking for?")

if st.button("Search"):
    if not query.strip() or not passages:
        st.warning("Enter a query and provide readable documents.")
    else:
        try:
            texts = [text for source, text in passages]
            vectorizer = TfidfVectorizer()
            vectors = vectorizer.fit_transform(texts)
            query_vector = vectorizer.transform([query])
            scores = cosine_similarity(query_vector, vectors)[0]
            results = scores.argsort()[::-1][:5]

            if scores[results[0]] == 0:
                st.info("No matching passages found.")
            else:
                for index in results:
                    if scores[index] > 0:
                        source, text = passages[index]
                        st.subheader(source)
                        st.caption(f"Similarity: {scores[index]:.2f}")
                        st.text(text)
                        st.divider()
        except ValueError:
            st.warning("No searchable words found.")