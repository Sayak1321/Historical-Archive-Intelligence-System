import streamlit as st
import json
import os

st.title("🔍 Search Archive")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "documents.json")

with open(DATA_PATH, "r", encoding="utf-8") as f:
    documents = json.load(f)

query = st.text_input("Search across historical documents")

with st.sidebar:
    st.header("Filters")
    year_range = st.slider("Year Range", 1700, 1950, (1850, 1920))
    doc_type = st.multiselect(
        "Document Type",
        ["Letter", "Newspaper", "Manuscript"]
    )

st.divider()

for doc in documents:
    if year_range[0] <= doc["year"] <= year_range[1]:
        st.subheader(doc["title"])
        st.caption(f"{doc['year']} • {doc['type']} • {doc['source']}")
        st.write(doc["summary"])
        st.markdown("**Entities:** " + ", ".join(doc["entities"]))
        st.button("📄 View Document", key=doc["id"])
        st.divider()