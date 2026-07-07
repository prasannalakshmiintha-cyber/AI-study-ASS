import streamlit as st
import os
from dotenv import load_dotenv
import pdf_helper
import gemini_helper
# Load environment variables
load_dotenv()
# Page configuration
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)
# Custom Premium CSS Styling
st.markdown("""
<style>
    /* Global style overrides */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Plus+Jakarta+Sans:wght@300;400;500;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    /* Main custom header container */
    .main-header {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #d946ef 100%);
        padding: 35px 25px;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 30px;
        box-shadow: 0 10px 30px rgba(139, 92, 246, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    .main-header h1 {
        font-size: 2.8rem;
        font-weight: 800;
        margin: 0 0 8px 0;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.95;
        margin: 0;
        font-weight: 300;
    }
    /* Glassmorphism Containers */
    .glass-card {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 24px;
        backdrop-filter: blur(10px);
        margin-bottom: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.15);
    }
    .sidebar-section {
        background: rgba(99, 102, 241, 0.05);
        border: 1px solid rgba(99, 102, 241, 0.1);
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 15px;
    }
    /* Premium styled buttons */
    .stButton>button {
        background: linear-gradient(135deg, #6366f1 0%, #4f46e5 100%) !important;
        color: white !important;
        border-radius: 10px !important;
        border: none !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.2) !important;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #4f46e5 0%, #4338ca 100%) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(99, 102, 241, 0.35) !important;
    }
    .stButton>button:active {
        transform: translateY(0px) !important;
    }
    /* Custom CSS Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(255, 255, 255, 0.01);
        padding: 6px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.03);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px !important;
        padding: 10px 20px !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
        transition: all 0.25s ease !important;
        border: 1px solid transparent !important;
        background-color: transparent !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
        color: white !important;
        box-shadow: 0 4px 15px rgba(139, 92, 246, 0.2) !important;
    }
    /* Hover Flip Flashcards */
    .flip-card {
        background-color: transparent;
        width: 100%;
        height: 260px;
        perspective: 1000px;
        margin: 20px 0;
        cursor: pointer;
    }
    .flip-card-inner {
        position: relative;
        width: 100%;
        height: 100%;
        text-align: center;
        transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1);
        transform-style: preserve-3d;
    }
    .flip-card:hover .flip-card-inner {
        transform: rotateY(180deg);
    }
    .flip-card-front, .flip-card-back {
        position: absolute;
        width: 100%;
        height: 100%;
        -webkit-backface-visibility: hidden;
        backface-visibility: hidden;
        border-radius: 18px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        padding: 30px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        border: 1px solid rgba(255,255,255,0.06);
    }
    .flip-card-front {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%);
        color: #f3f4f6;
    }
    .flip-card-back {
        background: linear-gradient(135deg, #030712 0%, #111827 100%);
        color: #38bdf8;
        transform: rotateY(180deg);
        border: 1px solid rgba(56, 189, 248, 0.2);
    }
    /* Status badges */
    .status-badge {
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
        margin-top: 5px;
    }
    .status-active {
        background-color: rgba(16, 185, 129, 0.15);
        color: #10b981;
        border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .status-missing {
        background-color: rgba(239, 68, 68, 0.15);
        color: #ef4444;
        border: 1px solid rgba(239, 68, 68, 0.3);
    }
</style>
""", unsafe_allow_html=True)
# ----------------- SESSION STATE SETUP -----------------
# API Key
if "api_key" not in st.session_state:
    # Try fetching from environment first
    st.session_state.api_key = os.getenv("GEMINI_API_KEY", "")
# Uploaded Files Storage
if "uploaded_docs" not in st.session_state:
    st.session_state.uploaded_docs = {}  # filename: extracted_text
# Selected Doc for Study
if "selected_doc" not in st.session_state:
    st.session_state.selected_doc = None
# Chat History
if "chat_history" not in st.session_state:
    st.session_state.chat_history = {}  # filename: list of messages
# Quiz State
if "quiz_questions" not in st.session_state:
    st.session_state.quiz_questions = []
if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False
if "quiz_doc_source" not in st.session_state:
    # Tracks which document the quiz was generated from to handle context changes
    st.session_state.quiz_doc_source = None
# Flashcard State
if "flashcards" not in st.session_state:
    st.session_state.flashcards = []
if "current_card_index" not in st.session_state:
    st.session_state.current_card_index = 0
if "flashcards_doc_source" not in st.session_state:
    st.session_state.flashcards_doc_source = None
# Selected Model
if "selected_model" not in st.session_state:
    st.session_state.selected_model = "gemini-1.5-flash"
# ----------------- SIDEBAR -----------------
with st.sidebar:
    st.markdown("<h2 style='margin-top: 0;'>⚙️ Workspace Panel</h2>", unsafe_allow_html=True)
    
    # 1. API Key Setup
    with st.container(border=True):
        st.markdown("**1. Gemini API Configuration**")
        key_input = st.text_input(
            "Enter Gemini API Key:",
            value=st.session_state.api_key,
            type="password",
            help="Get your API key from Google AI Studio"
        )
        
        if key_input:
            st.session_state.api_key = key_input
            
        # Verify API Key Status
        if st.session_state.api_key:
            # Simple caching to avoid verification call on every reload
            if "api_verified" not in st.session_state or st.session_state.get("last_verified_key") != st.session_state.api_key:
                is_valid, err_msg = gemini_helper.verify_api_key(st.session_state.api_key)
                st.session_state.api_verified = is_valid
                st.session_state.api_error = err_msg
                st.session_state.last_verified_key = st.session_state.api_key
            
            if st.session_state.api_verified:
                st.markdown('<div class="status-badge status-active">✓ API Connected</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="status-badge status-missing">✗ Verification Failed</div>', unsafe_allow_html=True)
                st.caption(f"Error: {st.session_state.api_error}")
        else:
            st.markdown('<div class="status-badge status-missing">⚠ API Key Required</div>', unsafe_allow_html=True)
            
    # 2. Select Model Configuration
    st.session_state.selected_model = st.selectbox(
        "Choose AI Engine Model:",
        options=["gemini-1.5-flash", "gemini-1.5-pro", "gemini-2.5-flash", "gemini-2.0-flash"],
        index=0,
        help="gemini-1.5-flash is recommended for speed and standard tasks; gemini-1.5-pro for advanced reasoning."
    )
    
    # 3. Document Upload
    with st.container(border=True):
        st.markdown("**2. Document Uploads**")
        uploaded_files = st.file_uploader(
            "Upload Notes (PDF or TXT):",
            type=["pdf", "txt"],
            accept_multiple_files=True
        )
        
        if uploaded_files:
            for file in uploaded_files:
                if file.name not in st.session_state.uploaded_docs:
                    with st.spinner(f"Extracting text from {file.name}..."):
                        file_bytes = file.read()
                        if file.name.endswith(".pdf"):
                            extracted = pdf_helper.extract_text_from_pdf(file_bytes)
                        else:
                            extracted = pdf_helper.extract_text_from_txt(file_bytes)
                        
                        if not extracted.startswith("Error:"):
                            st.session_state.uploaded_docs[file.name] = extracted
                        else:
                            st.error(f"Failed to read {file.name}: {extracted}")
                            
        # Document Selection dropdown
        if st.session_state.uploaded_docs:
            doc_options = list(st.session_state.uploaded_docs.keys())
            
            # Auto-select the first doc if none selected
            if st.session_state.selected_doc not in doc_options:
                st.session_state.selected_doc = doc_options[0]
                
            selected = st.selectbox(
                "Active Study Document:",
                options=doc_options,
                index=doc_options.index(st.session_state.selected_doc)
            )
            st.session_state.selected_doc = selected
            
            # Show word count
            active_text = st.session_state.uploaded_docs[selected]
            w_count = pdf_helper.get_word_count(active_text)
            st.markdown(f"**Words**: `{w_count:,}` | **Size**: `{len(active_text)/1024:.1f} KB`")
            
            # Remove Doc Option
            if st.button("Delete Active Document", type="secondary"):
                del st.session_state.uploaded_docs[selected]
                st.session_state.selected_doc = None
                st.rerun()
        else:
            st.info("No documents uploaded yet. You can still use the Explainer and Chat with general queries.")
            st.session_state.selected_doc = None
# ----------------- MAIN LAYOUT -----------------
# Application Header
st.markdown("""
<div class="main-header">
    <h1>🎓 AI Study Assistant Agent</h1>
    <p>Upload your notes, generate interactive summaries, test yourself with quizzes, and explain hard concepts instantly.</p>
</div>
""", unsafe_allow_html=True)
# Main Navigation Tabs
tab_chat, tab_summary, tab_quiz, tab_flashcard, tab_explainer = st.tabs([
    "💬 Study Chat",
    "📝 Note Summarizer",
    "🧠 Interactive Quiz",
    "🎴 Flashcards",
    "💡 Concept Explainer"
])
# Active Notes Content
active_text = st.session_state.uploaded_docs.get(st.session_state.selected_doc, "") if st.session_state.selected_doc else ""
# Helper to verify key before action
def check_api_key_valid():
    if not st.session_state.api_key:
        st.warning("⚠️ Please provide a valid Gemini API Key in the sidebar configuration to execute this action.")
        return False
    if not st.session_state.get("api_verified", False):
        st.error("⚠️ The provided Gemini API Key is invalid or verification failed. Please check your key in the sidebar.")
        return False
    return True
# ==========================================
# TAB 1: STUDY CHAT
# ==========================================
with tab_chat:
    st.markdown("### 💬 Conversational Study Chat")
    
    # Initialize message list for current active document (or general chat)
    chat_key = st.session_state.selected_doc if st.session_state.selected_doc else "general_chat"
    if chat_key not in st.session_state.chat_history:
        st.session_state.chat_history[chat_key] = []
        
    chat_messages = st.session_state.chat_history[chat_key]
    
    # Active Doc Context Alert
    if st.session_state.selected_doc:
        st.info(f"👉 Currently chatting with context from: **{st.session_state.selected_doc}**")
    else:
        st.warning("👉 Chatting without document context. The agent will reply based on general knowledge. Upload notes to chat about them!")
    # Display Chat History
    for msg in chat_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    # Chat Input
    if prompt := st.chat_input("Ask a study question or prompt..."):
        # Add user message to history
        chat_messages.append({"role": "user", "content": prompt})
        
        # Display user message instantly
        with st.chat_message("user"):
            st.markdown(prompt)
            
        # Get AI Response
        if check_api_key_valid():
            with st.spinner("AI is thinking..."):
                ai_response = gemini_helper.get_chat_response(
                    api_key=st.session_state.api_key,
                    text=active_text,
                    chat_history=chat_messages[:-1],  # send historical messages
                    new_message=prompt,
                    model_name=st.session_state.selected_model
                )
            
            chat_messages.append({"role": "assistant", "content": ai_response})
            
            # Display assistant message
            with st.chat_message("assistant"):
                st.markdown(ai_response)
                
            st.rerun()
    # Chat Actions
    if chat_messages:
        col1, col2 = st.columns([1, 4])
        with col1:
            if st.button("🗑️ Clear History"):
                st.session_state.chat_history[chat_key] = []
                st.rerun()
        with col2:
            # Download chat history
            history_text = "\n".join([f"[{m['role'].upper()}]: {m['content']}" for m in chat_messages])
            st.download_button(
                label="📥 Export Chat Log (Txt)",
                data=history_text,
                file_name=f"chat_log_{chat_key.replace('.', '_')}.txt",
                mime="text/plain"
            )
# ==========================================
# TAB 2: NOTE SUMMARIZER
# ==========================================
with tab_summary:
    st.markdown("### 📝 Smart Document Summarizer")
    
    if not st.session_state.selected_doc:
        st.info("ℹ️ Please upload a document and select it in the sidebar to generate a summary.")
    else:
        st.markdown(f"Summarizing active document: **{st.session_state.selected_doc}**")
        
        col1, col2 = st.columns(2)
        with col1:
            summary_length = st.select_slider(
                "Detail Level / Length:",
                options=["short", "medium", "long"],
                value="medium",
                help="Short: quick highlights. Medium: comprehensive key notes. Long: detailed analysis."
            )
        with col2:
            summary_format = st.selectbox(
                "Target Style / Focus:",
                options=["Standard Study Guide", "Conceptual Outline", "Actionable Key Points"],
                index=0
            )
            
        # Unique session key for current summary
        summary_key = f"summary_{st.session_state.selected_doc}_{summary_length}_{summary_format.replace(' ', '_')}"
        
        if st.button("✨ Generate Summary", type="primary"):
            if check_api_key_valid():
                with st.spinner("Analyzing document structure & generating summary..."):
                    # Pass format and length details
                    full_format = f"{summary_format} (Length: {summary_length})"
                    summary_result = gemini_helper.generate_summary(
                        api_key=st.session_state.api_key,
                        text=active_text,
                        length=full_format,
                        model_name=st.session_state.selected_model
                    )
                    st.session_state[summary_key] = summary_result
                    
        # Display summary if generated
        if summary_key in st.session_state:
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown(st.session_state[summary_key])
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Download summary
            st.download_button(
                label="📥 Download Summary (Markdown)",
                data=st.session_state[summary_key],
                file_name=f"summary_{st.session_state.selected_doc.replace('.', '_')}.md",
                mime="text/markdown"
            )
# ==========================================
# TAB 3: INTERACTIVE QUIZZES
# ==========================================
with tab_quiz:
    st.markdown("### 🧠 Dynamic MCQ Quiz Generator")
    
    if not st.session_state.selected_doc:
        st.info("ℹ️ Please upload and select a study document to generate a quiz.")
    else:
        st.markdown(f"Generating multiple choice quiz for: **{st.session_state.selected_doc}**")
        
        col_q, col_gen = st.columns([1, 2])
        with col_q:
            num_q = st.number_input("Number of Questions:", min_value=3, max_value=15, value=5, step=1)
            
        # Trigger Generation
        if st.button("🎯 Generate New Quiz", type="primary") or (st.session_state.quiz_doc_source != st.session_state.selected_doc and len(st.session_state.quiz_questions) == 0):
            if check_api_key_valid():
                with st.spinner("Crafting customized testing questions..."):
                    generated_questions = gemini_helper.generate_quiz(
                        api_key=st.session_state.api_key,
                        text=active_text,
                        num_questions=num_q,
                        model_name=st.session_state.selected_model
                    )
                    if generated_questions:
                        st.session_state.quiz_questions = generated_questions
                        st.session_state.quiz_answers = {}
                        st.session_state.quiz_submitted = False
                        st.session_state.quiz_doc_source = st.session_state.selected_doc
                        st.rerun()
                    else:
                        st.error("Failed to generate quiz. Try again or check the document contents.")
        # Render Quiz Form
        if st.session_state.quiz_questions:
            st.markdown("---")
            st.markdown("### Test Your Knowledge!")
            st.caption("Select your answers for each question below and click Submit at the bottom.")
            
            # Interactive form
            for idx, q in enumerate(st.session_state.quiz_questions):
                st.markdown(f"<div class='glass-card'>", unsafe_allow_html=True)
                st.markdown(f"**Question {idx+1}:** {q['question']}")
                
                options = q['options']
                radio_key = f"quiz_q_{idx}"
                
                # Retrieve previously selected index if exists
                current_selection = st.session_state.quiz_answers.get(radio_key, None)
                pre_selected_idx = options.index(current_selection) if current_selection in options else None
                
                user_choice = st.radio(
                    f"Choose option for Question {idx+1}:",
                    options,
                    index=pre_selected_idx,
                    key=radio_key,
                    disabled=st.session_state.quiz_submitted,
                    label_visibility="collapsed"
                )
                
                if user_choice:
                    st.session_state.quiz_answers[radio_key] = user_choice
                    
                # Results Feedback
                if st.session_state.quiz_submitted:
                    correct_opt = options[q['correct_index']]
                    user_opt = st.session_state.quiz_answers.get(radio_key, None)
                    
                    if user_opt == correct_opt:
                        st.success(f"✓ Correct! Answer is: {correct_opt}")
                    else:
                        st.error(f"✗ Incorrect. Your answer: {user_opt or 'None selected'}. Correct answer: {correct_opt}")
                    
                    st.info(f"💡 **Explanation:** {q['explanation']}")
                    
                st.markdown("</div>", unsafe_allow_html=True)
            
            # Submit/Reset Button Action
            if not st.session_state.quiz_submitted:
                if st.button("Submit My Answers", type="primary"):
                    st.session_state.quiz_submitted = True
                    st.rerun()
            else:
                # Scoreboard Calculation
                score = 0
                for idx, q in enumerate(st.session_state.quiz_questions):
                    radio_key = f"quiz_q_{idx}"
                    correct_opt = q['options'][q['correct_index']]
                    user_opt = st.session_state.quiz_answers.get(radio_key, None)
                    if user_opt == correct_opt:
                        score += 1
                
                pct = (score / len(st.session_state.quiz_questions)) * 100
                
                st.markdown(f"### 🎉 Quiz Finished! Your Score: **{score} / {len(st.session_state.quiz_questions)}** ({pct:.1f}%)")
                st.progress(score / len(st.session_state.quiz_questions))
                
                if st.button("Clear Quiz & Reset"):
                    st.session_state.quiz_questions = []
                    st.session_state.quiz_answers = {}
                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_doc_source = None
                    st.rerun()
# ==========================================
# TAB 4: INTERACTIVE FLASHCARDS
# ==========================================
with tab_flashcard:
    st.markdown("### 🎴 Visual Flip Flashcards")
    
    if not st.session_state.selected_doc:
        st.info("ℹ️ Please upload and select a study document to generate flashcards.")
    else:
        st.markdown(f"Generating flashcard deck for: **{st.session_state.selected_doc}**")
        
        col_c, col_fc_gen = st.columns([1, 2])
        with col_c:
            num_cards = st.number_input("Number of Flashcards:", min_value=3, max_value=12, value=6, step=1)
            
        # Generation Trigger
        if st.button("🎴 Generate Flashcards", type="primary") or (st.session_state.flashcards_doc_source != st.session_state.selected_doc and len(st.session_state.flashcards) == 0):
            if check_api_key_valid():
                with st.spinner("Extracting terminology and facts..."):
                    generated_fc = gemini_helper.generate_flashcards(
                        api_key=st.session_state.api_key,
                        text=active_text,
                        num_cards=num_cards,
                        model_name=st.session_state.selected_model
                    )
                    if generated_fc:
                        st.session_state.flashcards = generated_fc
                        st.session_state.current_card_index = 0
                        st.session_state.flashcards_doc_source = st.session_state.selected_doc
                        st.rerun()
                    else:
                        st.error("Failed to generate flashcards. Try again or check the document contents.")
                        
        # Render Deck
        if st.session_state.flashcards:
            st.markdown("---")
            card = st.session_state.flashcards[st.session_state.current_card_index]
            
            # Hover Flip Card CSS + HTML
            card_html = f"""
            <div class="flip-card">
              <div class="flip-card-inner">
                <div class="flip-card-front">
                  <div style="font-size: 0.9rem; opacity: 0.7; margin-bottom: 12px; text-transform: uppercase; letter-spacing: 1.5px; color: #a5b4fc;">Flashcard {st.session_state.current_card_index + 1} of {len(st.session_state.flashcards)}</div>
                  <div style="font-size: 1.4rem; font-weight: 700; line-height: 1.4; max-width: 90%;">{card['front']}</div>
                  <div style="font-size: 0.8rem; margin-top: 25px; opacity: 0.6; font-style: italic;">(Hover or tap to reveal)</div>
                </div>
                <div class="flip-card-back">
                  <div style="font-size: 0.9rem; opacity: 0.7; margin-bottom: 12px; text-transform: uppercase; letter-spacing: 1.5px; color: #38bdf8;">Explanation / Answer</div>
                  <div style="font-size: 1.25rem; font-weight: 500; line-height: 1.5; color: #f3f4f6; max-width: 90%;">{card['back']}</div>
                </div>
              </div>
            </div>
            """
            st.markdown(card_html, unsafe_allow_html=True)
            
            # Flashcard Deck Navigation Controls
            col_prev, col_stat, col_next = st.columns([1, 2, 1])
            with col_prev:
                if st.button("⬅ Previous Card", disabled=st.session_state.current_card_index == 0, use_container_width=True):
                    st.session_state.current_card_index -= 1
                    st.rerun()
            with col_stat:
                st.markdown(f"<div style='text-align: center; line-height: 40px; font-weight: 600; color: #8b5cf6;'>Card {st.session_state.current_card_index + 1} of {len(st.session_state.flashcards)}</div>", unsafe_allow_html=True)
            with col_next:
                if st.button("Next Card ➡", disabled=st.session_state.current_card_index == len(st.session_state.flashcards) - 1, use_container_width=True):
                    st.session_state.current_card_index += 1
                    st.rerun()
                    
            if st.button("🗑️ Reset Flashcard Session", use_container_width=True):
                st.session_state.flashcards = []
                st.session_state.current_card_index = 0
                st.session_state.flashcards_doc_source = None
                st.rerun()
# ==========================================
# TAB 5: CONCEPT EXPLAINER
# ==========================================
with tab_explainer:
    st.markdown("### 💡 Concept Explainer & Analogy Generator")
    st.markdown("Need a difficult topic broken down? Put a term or theory below, choose your style, and let AI explain it.")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        concept_input = st.text_input("Enter the topic or concept:", placeholder="e.g. Backpropagation, Photosynthesis, Bayes Theorem...")
    with col2:
        explanation_style = st.selectbox(
            "Explanation Style:",
            options=[
                "ELI5 (Explain Like I'm 5)",
                "Analogy & Metaphors",
                "Technical Deep Dive",
                "Socratic / Conceptual Breakdown"
            ],
            index=0
        )
        
    # Option to limit concept check using the document context
    use_context = st.checkbox("Base explanation on active study document context", value=bool(st.session_state.selected_doc), disabled=not st.session_state.selected_doc)
    
    # Generate Explanation Action
    if st.button("💡 Explain Concept", type="primary"):
        if check_api_key_valid():
            if not concept_input:
                st.warning("Please type in a concept or term first.")
            else:
                with st.spinner("Deconstructing concept and formulating explanation..."):
                    context_text = active_text if use_context else ""
                    explanation = gemini_helper.explain_concept(
                        api_key=st.session_state.api_key,
                        text=context_text,
                        concept=concept_input,
                        style=explanation_style,
                        model_name=st.session_state.selected_model
                    )
                    
                    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
                    st.markdown(f"### Explanation for: *{concept_input}*")
                    st.caption(f"Style: {explanation_style}")
                    st.markdown("---")
                    st.markdown(explanation)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                    # Add download button for this explanation
                    st.download_button(
                        label="📥 Download Explanation",
                        data=explanation,
                        file_name=f"explanation_{concept_input.replace(' ', '_')}.md",
                        mime="text/markdown"
                    )
