"""
Railway Passenger Information & Station Process Explainer Bot
A Streamlit-based GenAI chatbot powered by Gemini Flash.
"""

import streamlit as st
from knowledge_base import retrieve_relevant_chunks
from gemini_api import create_client, generate_response

# ── Page Config ──────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Railway Info Assistant",
    page_icon="🚆",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    .main .block-container {
        max-width: 850px;
        padding-top: 2rem;
    }

    /* Header banner */
    .hero-banner {
        background: linear-gradient(135deg, #1a237e 0%, #0d47a1 50%, #01579b 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        color: white;
        text-align: center;
        box-shadow: 0 4px 20px rgba(26, 35, 126, 0.3);
    }
    .hero-banner h1 {
        font-family: 'Inter', sans-serif;
        font-size: 1.9rem;
        font-weight: 700;
        margin: 0 0 0.3rem 0;
        letter-spacing: -0.02em;
    }
    .hero-banner p {
        font-family: 'Inter', sans-serif;
        font-size: 0.95rem;
        opacity: 0.9;
        margin: 0;
    }

    /* Info chips */
    .chip-container {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        justify-content: center;
        margin: 1rem 0 1.5rem 0;
    }
    .chip {
        background: #e3f2fd;
        color: #1565c0;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-size: 0.82rem;
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        border: 1px solid #bbdefb;
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: #f5f7ff;
    }
    section[data-testid="stSidebar"] .block-container {
        padding-top: 1.5rem;
    }

    /* Chat messages */
    .stChatMessage {
        font-family: 'Inter', sans-serif;
        border-radius: 12px;
    }

    /* Disclaimer box */
    .disclaimer-box {
        background: #fff3e0;
        border-left: 4px solid #ff9800;
        padding: 0.8rem 1.2rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
        font-size: 0.85rem;
        font-family: 'Inter', sans-serif;
        color: #e65100;
    }

    /* Footer */
    .footer {
        text-align: center;
        padding: 1.5rem 0 0.5rem 0;
        color: #9e9e9e;
        font-size: 0.78rem;
        font-family: 'Inter', sans-serif;
        border-top: 1px solid #eeeeee;
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ──────────────────────────────────────────────────────────────────

def _get_api_key():
    """Resolve API key: Streamlit secrets (deployed) > sidebar input (local)."""
    try:
        return st.secrets["GOOGLE_API_KEY"]
    except (KeyError, FileNotFoundError):
        return None


with st.sidebar:
    st.markdown("### ⚙️ Configuration")

    secrets_key = _get_api_key()
    if secrets_key:
        api_key = secrets_key
        st.success("API key loaded from secrets", icon="✅")
    else:
        api_key = st.text_input(
            "Google AI Studio API Key",
            type="password",
            placeholder="Enter your Gemini API key...",
            help="Get your free API key from https://aistudio.google.com/apikey",
        )

    st.divider()

    st.markdown("### 📋 Sample Questions")
    sample_questions = [
        "Explain different railway ticket types",
        "What are boarding rules at major stations?",
        "Explain platform numbering and usage",
        "What facilities are available at stations?",
        "What are the classes of travel in Indian Railways?",
        "What are the rules regarding luggage on trains?",
        "Tell me about Tatkal ticket booking",
        "What safety rules should passengers follow?",
    ]

    for q in sample_questions:
        if st.button(q, key=f"sample_{q}", use_container_width=True):
            st.session_state["prefill_query"] = q

    st.divider()

    st.markdown("### ℹ️ About")
    st.markdown(
        """
        This bot **explains** railway passenger processes.
        It does **not** book tickets, track trains, or calculate fares.

        **Powered by:**
        - Google Gemini Flash
        - Streamlit
        - AI Avengers Team
        """
    )

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ── Main Content ─────────────────────────────────────────────────────────────

st.markdown("""
<div class="hero-banner">
    <h1>🚆 Railway Information Assistant</h1>
    <p>Your AI guide to understanding railway processes, rules, and station facilities</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="chip-container">
    <span class="chip">🎫 Ticket Types</span>
    <span class="chip">🚉 Boarding Rules</span>
    <span class="chip">🔢 Platform Info</span>
    <span class="chip">🏛️ Station Facilities</span>
    <span class="chip">📜 Railway Rules</span>
    <span class="chip">🚄 Train Types</span>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="disclaimer-box">
    <strong>Disclaimer:</strong> This assistant provides informational explanations only.
    It cannot book tickets, track trains, or calculate fares.
    For those services, please visit
    <a href="https://www.irctc.co.in" target="_blank">irctc.co.in</a>
    or contact Rail Madad (139).
</div>
""", unsafe_allow_html=True)

# ── Chat Logic ───────────────────────────────────────────────────────────────

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="🚆" if message["role"] == "assistant" else None):
        st.markdown(message["content"])

prefill = st.session_state.pop("prefill_query", None)
user_input = st.chat_input("Ask about railway processes, ticket types, station facilities...")

query = prefill or user_input

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    if not api_key:
        assistant_msg = (
            "Please enter your **Google AI Studio API key** in the sidebar to get started.\n\n"
            "You can get a free key at [Google AI Studio](https://aistudio.google.com/apikey)."
        )
        st.session_state.messages.append({"role": "assistant", "content": assistant_msg})
        with st.chat_message("assistant", avatar="🚆"):
            st.markdown(assistant_msg)
    else:
        client = create_client(api_key)
        context = retrieve_relevant_chunks(query)

        with st.chat_message("assistant", avatar="🚆"):
            with st.spinner("Looking up railway information..."):
                response_text = generate_response(client, context, query)
            st.markdown(response_text)

        st.session_state.messages.append({"role": "assistant", "content": response_text})

# ── Footer ───────────────────────────────────────────────────────────────────

st.markdown("""
<div class="footer">
    Built with ❤️ by AI Avengers | Railway Passenger Information Explainer Bot<br>
    Powered by Google Gemini Flash & Streamlit
</div>
""", unsafe_allow_html=True)
