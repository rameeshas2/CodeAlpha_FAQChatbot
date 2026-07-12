import streamlit as st
from chatbot import FAQChatbot

st.set_page_config(
    page_title="University Admissions Assistant",
    page_icon="◆",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@600;700&family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"] {
font-family: 'Inter', -apple-system, sans-serif;
color: #23262b;
}

header[data-testid="stHeader"] { background: transparent; }
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

.stApp {
background: #fbfaf8;
}

section[data-testid="stSidebar"] {
background: #ffffff;
border-right: 1px solid #e6e4df;
}

.block-container {
padding-top: 3.5rem;
max-width: 880px;
}

.sidebar-label {
color: #8a8579;
font-weight: 600;
font-size: 0.68rem;
text-transform: uppercase;
letter-spacing: 0.07em;
margin-top: 22px;
margin-bottom: 10px;
}

.eyebrow {
color: #6b6257;
font-size: 0.75rem;
font-weight: 600;
text-transform: uppercase;
letter-spacing: 0.09em;
margin-bottom: 10px;
}
.page-title {
font-family: 'Source Serif 4', serif;
font-size: 2.15rem;
font-weight: 700;
color: #1a1c20;
margin: 0 0 10px 0;
line-height: 1.2;
}
.page-sub {
color: #66605a;
font-size: 0.98rem;
margin-bottom: 30px;
max-width: 600px;
line-height: 1.6;
}

.chat-panel {
background: #ffffff;
border: 1px solid #e6e4df;
border-radius: 12px;
padding: 8px 0;
margin-bottom: 20px;
}

.chat-row {
display: flex;
gap: 12px;
padding: 16px 28px;
align-items: flex-start;
border-bottom: 1px solid #f2f0eb;
}
.chat-row:last-child { border-bottom: none; }
.chat-row.user { background: #fafaf8; }

.avatar {
width: 30px;
height: 30px;
border-radius: 6px;
display: flex;
align-items: center;
justify-content: center;
font-size: 0.72rem;
font-weight: 700;
flex-shrink: 0;
letter-spacing: 0.02em;
}
.avatar-bot {
background: #1a1c20;
color: #ffffff;
}
.avatar-user {
background: #e6e4df;
color: #4a473f;
}

.msg-body { flex: 1; padding-top: 4px; }
.msg-text {
font-size: 0.93rem;
line-height: 1.65;
color: #2a2d33;
}
.msg-meta {
color: #a39d8f;
font-size: 0.72rem;
margin-top: 6px;
}

.stat-row {
display: flex;
gap: 10px;
margin-bottom: 6px;
}
.stat-card {
background: #fbfaf8;
border: 1px solid #e6e4df;
border-radius: 8px;
padding: 10px 14px;
flex: 1;
}
.stat-label {
color: #8a8579;
font-size: 0.64rem;
text-transform: uppercase;
letter-spacing: 0.06em;
font-weight: 600;
margin-bottom: 3px;
}
.stat-value {
color: #1a1c20;
font-size: 1.15rem;
font-weight: 700;
}

.topic-chip {
background: #fbfaf8;
border: 1px solid #e6e4df;
border-radius: 6px;
padding: 8px 12px;
margin-bottom: 6px;
font-size: 0.8rem;
color: #4a473f;
line-height: 1.4;
}
.topic-chip:hover {
border-color: #c9c4b8;
}

div.stButton > button {
background: #1a1c20;
color: #ffffff;
border: none;
border-radius: 7px;
font-weight: 600;
font-size: 0.85rem;
padding: 9px 0;
}
div.stButton > button:hover {
background: #34373d;
}

[data-testid="stChatInput"] textarea {
border-radius: 8px !important;
border: 1px solid #d9d5c9 !important;
background: #ffffff !important;
color: #23262b !important;
}
[data-testid="stChatInput"] textarea:focus {
border-color: #1a1c20 !important;
box-shadow: 0 0 0 1px #1a1c20 !important;
}

[data-testid="stChatInput"] {
    background: #fbfaf8 !important;
}
[data-testid="stBottomBlockContainer"] {
    background: #fbfaf8 !important;
}
[data-testid="stChatInput"] textarea {
    border-radius: 8px !important;
    border: 1px solid #e6e4df !important;
    background: #ffffff !important;
    color: #23262b !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #a39d8f !important;
}
[data-testid="stChatInput"] textarea:focus {
    border-color: #1a1c20 !important;
    box-shadow: 0 0 0 1px #1a1c20 !important;
}
[data-testid="stChatInputSubmitButton"] {
    background: #1a1c20 !important;
    border-radius: 6px !important;
    border: none !important;
}
[data-testid="stChatInputSubmitButton"]:hover {
    background: #34373d !important;
}
[data-testid="stChatInputSubmitButton"] svg {
    fill: #ffffff !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- Chat state ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

if len(st.session_state.messages) == 0:
    st.session_state.messages.append({
        "role": "bot",
        "content": "Welcome. I can help with admissions questions covering eligibility, fees, scholarships, hostel accommodation, deadlines, and related policies.",
        "meta": ""
    })

@st.cache_resource
def load_bot():
    return FAQChatbot("faqs.json")

bot = load_bot()

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown('<div class="sidebar-label">Match Sensitivity</div>', unsafe_allow_html=True)
    threshold = st.slider("Confidence Threshold", 0.0, 1.0, 0.3, 0.05, label_visibility="collapsed")

    st.markdown(
        f'<div class="stat-row">'
        f'<div class="stat-card"><div class="stat-label">FAQs Loaded</div><div class="stat-value">{len(bot.questions)}</div></div>'
        f'<div class="stat-card"><div class="stat-label">Engine</div><div class="stat-value" style="font-size:0.85rem;">TF-IDF</div></div>'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="sidebar-label">Sample Questions</div>', unsafe_allow_html=True)
    for q in bot.questions[:8]:
        st.markdown(f'<div class="topic-chip">{q}</div>', unsafe_allow_html=True)

    st.markdown("<div style='margin-top:18px;'></div>", unsafe_allow_html=True)
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ---------- Header ----------
st.markdown(
    '<div class="eyebrow">CodeAlpha AI Internship · Task 2</div>'
    '<div class="page-title">University Admissions Assistant</div>'
    '<div class="page-sub">An NLP-based chatbot that matches natural-language questions to the most relevant admissions FAQ using TF-IDF vectorization and cosine similarity.</div>',
    unsafe_allow_html=True
)

# ---------- Chat panel ----------
rows = []
for msg in st.session_state.messages:
    if msg["role"] == "user":
        rows.append(
            '<div class="chat-row user">'
            '<div class="avatar avatar-user">YOU</div>'
            f'<div class="msg-body"><div class="msg-text">{msg["content"]}</div></div>'
            '</div>'
        )
    else:
        meta_html = f'<div class="msg-meta">{msg["meta"]}</div>' if msg.get("meta") else ""
        rows.append(
            '<div class="chat-row">'
            '<div class="avatar avatar-bot">FAQ</div>'
            f'<div class="msg-body"><div class="msg-text">{msg["content"]}</div>{meta_html}</div>'
            '</div>'
        )

st.markdown(f'<div class="chat-panel">{"".join(rows)}</div>', unsafe_allow_html=True)

# ---------- Chat input ----------
user_input = st.chat_input("Ask a question about admissions")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    answer, matched_question, score = bot.get_best_match(user_input, threshold=threshold)

    meta = ""
    if matched_question:
        meta = f'Matched — "{matched_question}" ({score*100:.0f}% confidence)'

    st.session_state.messages.append({"role": "bot", "content": answer, "meta": meta})
    st.rerun()