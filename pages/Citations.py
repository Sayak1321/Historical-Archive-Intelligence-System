import streamlit as st

st.title("📑 Citations & Export")

style = st.selectbox("Citation Style", ["APA", "MLA", "Chicago"])

citation = "Anonymous. Letter from Calcutta, 1872. National Archive."

st.code(citation)

st.download_button(
    "⬇ Download Citation",
    data=citation,
    file_name="citation.txt"
)