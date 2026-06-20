import streamlit as st
import requests
import json

st.set_page_config(page_title="AI Chatbot", page_icon="🤖", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #f5f7f8; }
    div.stButton > button:first-child {
        background-color: #4CAF50; color: white; border-radius: 8px; width: 100%; height: 3em; font-weight: bold;
    }
    .chat-box { padding: 15px; border-radius: 10px; margin-bottom: 10px; font-family: sans-serif; }
    .user-msg { background-color: #E3F2FD; border-left: 5px solid #2196F3; }
    .bot-msg { background-color: #E8F5E9; border-left: 5px solid #4CAF50; }
    </style>
    """, unsafe_allow_html=True)

st.title("🤖 My Simple AI Chatbot")
st.caption("Powered by Brijesh Jagatiya | Clean & Simple UI")
st.write("---")


API_KEY = "AQ.Ab8RN6JS82MSZ2w-skCsQHQwhs4kn-PPLxiIcm_oUNEYzhy7lg"  

def get_ai_response(user_query):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"
    headers = {'Content-Type': 'application/json'}
    payload = {"contents": [{"parts": [{"text": user_query}]}]}
    try:
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        response_data = response.json()
        if response.status_code == 200:
            return response_data['candidates'][0]['content']['parts'][0]['text']
        else:
            return f"Google API Error: {response_data.get('error', {}).get('message', 'Unknown Error')}"
    except Exception as e:
        return f"Connection Error: {str(e)}"


if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.sidebar.title("📜 Chat History")
st.sidebar.caption("Old questions you asked:")

if st.session_state.chat_history:
    # સાઇડબારમાં બધી જ હિસ્ટ્રી લિસ્ટ તરીકે દેખાશે
    for i, chat in enumerate(reversed(st.session_state.chat_history)):
        # ટૂંકું નામ બતાવવા માટે સવાલના પહેલા ૨૦ અક્ષર જ લીધા
        short_question = chat['user'][:20] + "..." if len(chat['user']) > 20 else chat['user']
        st.sidebar.markdown(f"**{i+1}.** {short_question}")
    
    st.sidebar.write("---")
    if st.sidebar.button("Clear History 🗑️"):
        st.session_state.chat_history = []
        st.rerun()
else:
    st.sidebar.write("*No chats yet.*")

with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Ask me Your Question:", placeholder="Type your message here...")
    submit_button = st.form_submit_button(label="Send")

if submit_button and user_input:
    with st.spinner("Thinking..."):
        bot_response = get_ai_response(user_input)
    st.session_state.chat_history.append({"user": user_input, "bot": bot_response})

if st.session_state.chat_history:
    st.write("### 💬 Current Chat")
    for chat in reversed(st.session_state.chat_history):
        st.markdown(f'<div class="chat-box user-msg"><strong>You:</strong> {chat["user"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="chat-box bot-msg"><strong>AI Bot:</strong> {chat["bot"]}</div>', unsafe_allow_html=True)