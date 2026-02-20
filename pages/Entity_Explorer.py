import streamlit as st
from pyvis.network import Network
import streamlit.components.v1 as components

st.title("🧠 Entity Explorer")

entity = st.text_input("Search Entity", "Calcutta")

st.subheader(f"Entity: {entity}")

st.write("Type: Place")
st.write("Active Years: 1700–Present")
st.write("Mentioned in 124 documents")

net = Network(height="400px", width="100%")
net.add_node("Calcutta")
net.add_node("British Administration")
net.add_node("Administrative Letter")

net.add_edge("Calcutta", "British Administration")
net.add_edge("Calcutta", "Administrative Letter")

net.save_graph("entity_graph.html")
components.html(open("entity_graph.html").read(), height=420)