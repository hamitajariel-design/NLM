import streamlit as st
from transformers import pipeline 

st.set_page_config(page_title="Text Summarization App")
st.title("Text Summerization App")
st.write("Enter text below to generate a summary.")

@st.cache_resource
def load_summarizer():
    return pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

summarizer = load_summarizer() 

text = st.text_area("Vendos textin ketu:", height=250)
max_length = st.slider("Maksimumi i gjatesise se permbledhjes:", 50, 300, 120)
min_length = st.slider("Minimumi i gjatesise se permbledhjes:", 10, 100, 30)

if st.button("Gjenero permbledhje"):
    if not text.strip():
        st.warning("Ju lutemi, vendosni tekstin per te permbledhur")
    else:
        with st.spinner("Duke gjeneruar permbledhjen..."):
            result = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False) 
            st.success("Permbledhja u krijua me sukses!")
            st.write(result[0]['summary_text'])
            