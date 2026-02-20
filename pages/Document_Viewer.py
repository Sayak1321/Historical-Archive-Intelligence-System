import streamlit as st
from utils.path import asset_path

st.title("📄 Document Viewer")

col1, col2 = st.columns(2)

with col1:
    st.image(
        asset_path("scans", "sample_letter.png"),
        caption="Original Scan",
        use_container_width=True
    )

with col2:
    st.subheader("OCR Text")
    st.text_area(
        "",
        value="This letter was written in Calcutta in 1872 concerning administrative reforms...",
        height=300
    )

    st.markdown("**Detected Entities:**")
    st.write("• Calcutta • 1872 • British Administration")

    st.markdown("**Scaled Summary:**")
    st.info("1872 administrative correspondence from Calcutta.")