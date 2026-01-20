import streamlit as st
from chatbot import get_answer

st.set_page_config(page_title="Chennai Food Chatbot")

st.title("🍛 Chennai Food Guide Chatbot")
st.write("Ask me about food places in Chennai")

question = st.text_input("Your question")

if question:
    with st.spinner("Finding best food places..."):
        answer = get_answer(question)
        st.success(answer)
