import streamlit as st
import requests
import os

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")
# BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="AI QA Assistant", layout="wide")
st.title("🤖 AI-Powered Manual Testing Assistant")

tab1, tab2 = st.tabs(["📋 Requirement Intelligence Engine", "💬 QA Copilot Chat"])

with tab1:
    st.header("Requirement Analysis & Test Generation")
    req_input = st.text_area("Paste Requirement / User Story here:", height=150, placeholder="As a user, I want to upload a profile image up to 5MB...")
    context_input = st.text_input("Application Context", value="E-commerce Platform / Web App")
    
    if st.button("Generate Test Intelligence", type="primary"):
        if req_input:
            with st.spinner("AI is parsing metrics and simulating failure modes..."):
                try:
                    res = requests.post(f"{BACKEND_URL}/api/v1/analyze", json={"text": req_input, "context": context_input})
                    if res.status_code == 200:
                        data = res.json()
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.subheader("🎯 Exploratory Charters")
                            for item in data['exploratory_charters']: st.markdown(f"- {item}")
                            
                            st.subheader("⚠️ Edge Case Scenarios")
                            for item in data['edge_cases']: st.markdown(f"- {item}")
                            
                            st.subheader("🛑 Negative Testing Scenarios")
                            for item in data['negative_cases']: st.markdown(f"- {item}")
                        
                        with col2:
                            st.subheader("📱 Recommended Device/Browser Matrix")
                            for item in data['matrix_recommendations']: st.markdown(f"- {item}")
                            
                            st.subheader("🔥 Risk Assessment Points")
                            for item in data['risk_factors']: st.markdown(f"- {item}")
                            
                            st.subheader("🔮 Predicted High-Defect Vectors")
                            for item in data['predicted_defect_areas']: st.markdown(f"- {item}")
                    else:
                        # Fetch the precise error dictionary sent by FastAPI
                        try:
                            error_detail = res.json().get("detail", res.text)
                        except Exception:
                            error_detail = res.text
                            
                        st.error(f"❌ Backend Server Error (Status {res.status_code}): {error_detail}")
                        # st.error("Error connecting with backend core services.")
                except Exception as e:
                    st.error(f"Connection failed: {str(e)}")
        else:
            st.warning("Please provide a valid requirement string.")

with tab2:
    st.header("QA Copilot Realtime Assistant")
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask about testing strategies, boundary issues, or Jira structures..."):
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        try:
            res = requests.post(f"{BACKEND_URL}/api/v1/chat", json={"message": prompt, "history": st.session_state.messages[:-1]})
            if res.status_code == 200:
                answer = res.json()["response"]
                with st.chat_message("assistant"):
                    st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception as e:
            st.error(f"Chat communication failure: {str(e)}")
