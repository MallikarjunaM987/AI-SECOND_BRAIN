import streamlit as st
from brain import ask_brain

# 🎨 Premium Page Configuration
st.set_page_config(page_title="AI Second Brain", page_icon="🧠", layout="centered")

# ✨ Custom Modern CSS (Mimicking the Chat Image)
st.markdown("""
<style>
    /* Dark Background */
    .stApp {
        background-color: #121212;
        color: #ffffff;
    }
    
    /* Header Styling */
    h1 {
        color: #ffffff;
        font-family: 'Inter', sans-serif;
        text-align: center;
        font-weight: 700;
        margin-bottom: 0px;
    }

    /* Force Chat Alignment */
    [data-testid="stChatMessage"] {
        display: flex;
        flex-direction: row;
        width: 100%;
        background-color: transparent !important;
    }

    /* User Message Container (Align Right) */
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageContent"]):has(div:contains("👤")),
    [data-testid="stChatMessage"]:has(svg[aria-label="User Avatar"]) {
        flex-direction: row-reverse !important;
        text-align: right;
    }

    /* User Bubble Color (Purple) */
    [data-testid="stChatMessage"]:has(div:contains("👤")) .st-emotion-cache-janm0z,
    [data-testid="stChatMessage"]:has(svg[aria-label="User Avatar"]) .st-emotion-cache-janm0z,
    .st-emotion-cache-janm0z { 
        background-color: #A020F0 !important;
        border-radius: 20px 20px 0px 20px !important;
        margin-left: auto;
    }

    /* Assistant Bubble Color (Dark Gray) */
    .st-emotion-cache-4oy321 {
        background-color: #2D2D2D !important;
        border-radius: 20px 20px 20px 0px !important;
        margin-right: auto;
    }

    /* Message Content Fix */
    [data-testid="stChatMessageContent"] {
        padding: 5px 15px !important;
    }

    /* Chat Input Styling */
    .stChatFloatingInputContainer {
        bottom: 20px;
        background-color: transparent !important;
    }
    
    .stChatInput {
        border-radius: 30px !important;
        border: 1px solid #444 !important;
        background-color: #1E1E1E !important;
    }

    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

st.title("🧠 AI Second Brain")
st.markdown("<p style='text-align: center; color: #888;'>Secure • Private • Local</p>", unsafe_allow_html=True)
st.write("---")

# Chat history storage
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Show previous messages with Avatars
for chat in st.session_state.chat_history:
    avatar = "👤" if chat["role"] == "user" else "🤖"
    with st.chat_message(chat["role"], avatar=avatar):
        st.markdown(chat["content"])

# Chat input area
if user_query := st.chat_input("Ask about your library..."):
    # 1. Add user message
    st.session_state.chat_history.append({"role": "user", "content": user_query})
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_query)

    # 2. Generate AI response
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner(" "):
            result = ask_brain(user_query)
            st.markdown(result["answer"])
            
            if result["sources"]:
                st.markdown(f"<small style='color: #888;'>Sources: {', '.join(result['sources'])}</small>", unsafe_allow_html=True)
    
    # 3. Add AI response to history
    st.session_state.chat_history.append({"role": "assistant", "content": result["answer"]})
