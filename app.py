import streamlit as st
import os

st.set_page_config(
    page_title="Notes AI",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ──────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Nền tổng */
.stApp {
    background-color: #0f0f0f;
    color: #e8e4dc;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #161616;
    border-right: 1px solid #2a2a2a;
}
[data-testid="stSidebar"] * {
    color: #c8c4bc !important;
}

/* Tiêu đề lớn */
.main-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.2rem;
    color: #e8e4dc;
    letter-spacing: -0.5px;
    margin-bottom: 0.2rem;
}
.main-sub {
    font-size: 0.85rem;
    color: #666;
    margin-bottom: 2rem;
    letter-spacing: 0.5px;
}

/* Chat bubbles */
[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
}
[data-testid="stChatMessageContent"] {
    background-color: #1a1a1a !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 12px !important;
    padding: 14px 18px !important;
    color: #e8e4dc !important;
    font-size: 0.95rem !important;
    line-height: 1.7 !important;
}

/* Chat input */
[data-testid="stChatInput"] textarea {
    background-color: #1a1a1a !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 12px !important;
    color: #e8e4dc !important;
    font-family: 'DM Sans', sans-serif !important;
}
[data-testid="stChatInput"] textarea:focus {
    border-color: #c8a96e !important;
    box-shadow: 0 0 0 2px rgba(200,169,110,0.15) !important;
}

/* Button */
.stButton > button {
    background-color: #c8a96e !important;
    color: #0f0f0f !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    padding: 0.5rem 1.2rem !important;
    width: 100% !important;
    transition: opacity 0.2s !important;
}
.stButton > button:hover {
    opacity: 0.85 !important;
}
.stButton > button:disabled {
    background-color: #2a2a2a !important;
    color: #555 !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #1a1a1a !important;
    border: 1px dashed #2a2a2a !important;
    border-radius: 10px !important;
    padding: 8px !important;
}

/* Expander (nguồn trích dẫn) */
[data-testid="stExpander"] {
    background-color: #161616 !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 10px !important;
}
[data-testid="stExpander"] summary {
    color: #888 !important;
    font-size: 0.82rem !important;
}

/* Spinner */
[data-testid="stSpinner"] {
    color: #c8a96e !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #0f0f0f; }
::-webkit-scrollbar-thumb { background: #2a2a2a; border-radius: 10px; }

/* Badge trạng thái */
.status-badge {
    display: inline-block;
    background: #1e2a1e;
    color: #6db86d;
    border: 1px solid #2d4a2d;
    border-radius: 20px;
    padding: 3px 12px;
    font-size: 0.75rem;
    font-weight: 500;
    margin-bottom: 1.5rem;
}
.status-badge-warn {
    background: #2a1e0f;
    color: #c8a96e;
    border-color: #4a3a1a;
}

/* Source card */
.source-card {
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    border-left: 3px solid #c8a96e;
    border-radius: 8px;
    padding: 10px 14px;
    margin-bottom: 8px;
    font-size: 0.83rem;
}
.source-card .src-file {
    color: #c8a96e;
    font-weight: 500;
    margin-bottom: 4px;
}
.source-card .src-text {
    color: #666;
    line-height: 1.5;
}
</style>
""", unsafe_allow_html=True)


# ── Import sau khi CSS load ──────────────────────────────────
from src.ingest import build_index, load_index
from src.chain import build_chain
from src.config import PERSIST_DIR, DATA_DIR


# ── Sidebar ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 📖 Notes AI")
    st.markdown("<div style='height:1px;background:#2a2a2a;margin:0.5rem 0 1.2rem'></div>", unsafe_allow_html=True)

    uploaded_files = st.file_uploader(
        "Thêm tài liệu", accept_multiple_files=True, type=["pdf"],
        label_visibility="collapsed"
    )
    st.markdown("<div style='margin-top:8px'></div>", unsafe_allow_html=True)

    btn_disabled = not uploaded_files
    if st.button("⚡  Index tài liệu", disabled=btn_disabled):
        os.makedirs(DATA_DIR, exist_ok=True)
        for f in uploaded_files:
            with open(os.path.join(DATA_DIR, f.name), "wb") as out:
                out.write(f.read())
        with st.spinner("Đang embed..."):
            vs = build_index()
            st.session_state["chain"] = build_chain(vs)
            st.session_state["indexed_files"] = [f.name for f in uploaded_files]
        st.rerun()

    # Load index sẵn có
    if "chain" not in st.session_state and os.path.exists(PERSIST_DIR):
        vs = load_index()
        st.session_state["chain"] = build_chain(vs)

    # Trạng thái
    st.markdown("<div style='height:1px;background:#2a2a2a;margin:1.2rem 0'></div>", unsafe_allow_html=True)
    if "chain" in st.session_state:
        files = st.session_state.get("indexed_files", [])
        st.markdown(f'<div class="status-badge">● Sẵn sàng</div>', unsafe_allow_html=True)
        if files:
            for f in files:
                st.markdown(f"<div style='font-size:0.8rem;color:#555;padding:2px 0'>📄 {f}</div>", unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-badge status-badge-warn">○ Chưa có tài liệu</div>', unsafe_allow_html=True)

    st.markdown("<div style='position:absolute;bottom:1.5rem;left:1.5rem;font-size:0.72rem;color:#333'>100% local · no API</div>", unsafe_allow_html=True)


# ── Main ─────────────────────────────────────────────────────
st.markdown('<div class="main-title">Chat with your notes</div>', unsafe_allow_html=True)
st.markdown('<div class="main-sub">CHẠY HOÀN TOÀN LOCAL</div>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Hiện lịch sử chat
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Màn hình trống
if not st.session_state["messages"]:
    st.markdown("""
    <div style='text-align:center;margin-top:5rem;color:#333'>
        <div style='font-size:2.5rem;margin-bottom:1rem'>📖</div>
        <div style='font-size:0.9rem'>Upload PDF ở sidebar, index xong rồi hỏi bất cứ thứ gì</div>
    </div>
    """, unsafe_allow_html=True)

# Chat input
if query := st.chat_input("Hỏi gì đó về tài liệu..."):
    if "chain" not in st.session_state:
        st.warning("Hãy upload và index tài liệu trước!")
    else:
        st.session_state["messages"].append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.write(query)

        with st.chat_message("assistant"):
            with st.spinner("Đang tìm kiếm..."):
                result = st.session_state["chain"].invoke({"query": query})

            if isinstance(result, dict):
                answer = result.get("result") or result.get("output") or str(result)
                sources = result.get("source_documents", [])
            else:
                answer = str(result)
                sources = []

            st.write(answer)

            if sources:
                with st.expander(f"📎 {len(sources)} nguồn tham khảo"):
                    for doc in sources:
                        fname = os.path.basename(doc.metadata.get("source", "unknown"))
                        page  = doc.metadata.get("page", "?")
                        preview = doc.page_content[:180].replace("\n", " ")
                        st.markdown(f"""
                        <div class="source-card">
                            <div class="src-file">📄 {fname} &nbsp;·&nbsp; trang {page}</div>
                            <div class="src-text">{preview}…</div>
                        </div>
                        """, unsafe_allow_html=True)

        st.session_state["messages"].append({"role": "assistant", "content": answer})