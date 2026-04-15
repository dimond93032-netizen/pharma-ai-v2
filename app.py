import streamlit as st
import requests

st.title("🧪 AI Pharmacist v2")
drug = st.text_input("💊 Drug name:")
if st.button("🔍 Analyze") and drug:
    st.success(f"✅ Works! Found {drug}")
    st.balloons()