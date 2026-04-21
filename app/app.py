import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))

import streamlit as st
from chatbot import predict

# Page config
st.set_page_config(
    page_title="MediBot - Disease Prediction",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .main { max-width: 750px; margin: 0 auto; }
    .stChatMessage { border-radius: 12px; margin-bottom: 8px; }
    .disclaimer {
        background-color: #fff3cd;
        border: 1px solid #ffc107;
        border-radius: 8px;
        padding: 10px 16px;
        font-size: 13px;
        color: #856404;
        margin-bottom: 1rem;
    }
    .title-area { text-align: center; padding: 1rem 0 0.5rem; }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="title-area">
    <h2>MediBot — Disease Prediction</h2>
    <p style="color: gray; font-size: 14px;">
        Describe your symptoms and I will suggest possible conditions
    </p>
</div>
""", unsafe_allow_html=True)

# Disclaimer
st.markdown("""
<div class="disclaimer">
    For educational purposes only. Not a substitute for professional medical advice.
    Always consult a qualified healthcare professional.
</div>
""", unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
    # Add welcome message
    st.session_state.messages.append({
        "role": "assistant",
        "content": "Hello! I am MedBot. Describe your symptoms and I will suggest possible conditions they may align with.\n\nFor example try: *I have fever, headache and body aches*"
    })

# Quick example buttons — only show if no user message yet
user_has_typed = any(m['role'] == 'user' for m in st.session_state.messages)

if not user_has_typed:
    st.markdown("**Try an example:**")
    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    with col1:
        if st.button("Fever + headache + body aches"):
            st.session_state.quick = "I have fever, headache and body aches"
    with col2:
        if st.button("Cough + night sweats + weight loss"):
            st.session_state.quick = "I have cough, night sweats and weight loss"
    with col3:
        if st.button("Nausea + vomiting + abdominal pain"):
            st.session_state.quick = "I have nausea, vomiting and abdominal pain"
    with col4:
        if st.button("Jaundice + dark urine + fatigue"):
            st.session_state.quick = "I have jaundice, dark urine and fatigue"

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle quick button input
if "quick" in st.session_state:
    prompt = st.session_state.quick
    del st.session_state.quick

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing symptoms..."):
            response = predict(prompt)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()

# Chat input
if prompt := st.chat_input("Describe your symptoms..."):

    # Validate input length
    if len(prompt.strip().split()) < 2:
        with st.chat_message("assistant"):
            st.markdown("Please describe your symptoms in more detail. For example: *I have fever, headache and sore throat*")
    else:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate and show response
        with st.chat_message("assistant"):
            with st.spinner("Analyzing symptoms..."):
                response = predict(prompt)
            st.markdown(response)

        st.session_state.messages.append({"role": "assistant", "content": response})

# Sidebar
with st.sidebar:
    st.markdown("### How it works")
    st.markdown("""
    1. **Retrieve** — Your symptoms are converted to a vector and matched against 25 disease profiles
    2. **Augment** — Top 3 matching diseases are retrieved with full details
    3. **Generate** — A structured response is formatted with confidence scores
    """)

    st.markdown("### Knowledge base")
    st.markdown("25 diseases including Influenza, COVID-19, Dengue, Malaria, Tuberculosis, Hepatitis and more.")

    st.markdown("---")
    st.markdown("### Tips")
    st.markdown("""
    - Be specific about symptoms
    - Mention duration if known
    - List multiple symptoms for better accuracy
    """)

    st.markdown("---")
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()