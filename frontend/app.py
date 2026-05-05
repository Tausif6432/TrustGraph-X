import streamlit as st
import requests

st.title("TrustGraph-X")

text = st.text_area("Enter News Text")
image = st.file_uploader("Image")
audio = st.file_uploader("Audio")

if st.button("Analyze"):
    data={}
    files={}
    
    if text:
        data["text"]=text
    if image:
        files["image"]=image
    if audio:
        files["audio"]=audio
    
    res = requests.post("http://127.0.0.1:8000/analyze",data=data,files=files)
    r = res.json()
    
    st.write("Result:", r["result"])
    st.write("AI Score:", r["ai_score"])
    st.write("Trust Score:", r["trust_score"])
    st.write("Reasons:", r["reasons"])
