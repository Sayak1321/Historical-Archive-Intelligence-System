import streamlit as st

st.set_page_config(
    page_title="Historical Archive Intelligence System",
    layout="wide"
)

st.title("🏛 Historical Archive Intelligence System")

st.markdown("""
Explore **centuries of historical documents** using AI-powered search,  
timeline exploration, and entity-based discovery.

📜 *Letters • Newspapers • Manuscripts • Archival Records*
""")

st.markdown("### 👉 Use the left sidebar to navigate")

st.image(
    "assets/scans/sample_letter.png",
    caption="Sample digitized historical document",
    use_container_width=True
)