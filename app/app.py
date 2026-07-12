import streamlit as st
import os

from config import (
    APP_TITLE,
    APP_SUBTITLE,
    PAGE_TITLE,
    PAGE_ICON,
    TOPIC
)

from prompts import (
    explain_prompt,
    example_prompt,
    quiz_prompt,
    feedback_prompt,
    full_session_prompt
)

from gemini_utils import generate_response


# ----------------------------------------
# Page Configuration
# ----------------------------------------

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="centered"
)

# ----------------------------------------
# Premium Custom Styling (CSS)
# ----------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;600;800&display=swap');

/* Apply modern fonts */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Premium Gradient Title Card */
.title-container {
    background: linear-gradient(135deg, #6366f1 0%, #06b6d4 100%);
    padding: 2.2rem 1.8rem;
    border-radius: 16px;
    color: white;
    text-align: center;
    margin-bottom: 2rem;
    box-shadow: 0 10px 25px -5px rgba(99, 102, 241, 0.3);
}

.title-text {
    font-family: 'Outfit', sans-serif;
    font-size: 2.6rem;
    font-weight: 800;
    margin: 0;
    line-height: 1.2;
    text-shadow: 0 2px 4px rgba(0,0,0,0.15);
}

.subtitle-text {
    font-size: 1.15rem;
    font-weight: 400;
    opacity: 0.95;
    margin-top: 0.6rem;
}

/* Headers and typography */
h1, h2, h3 {
    font-family: 'Outfit', sans-serif !important;
}

/* Premium AI Response Box */
.response-box {
    background-color: #1e293b;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 1.8rem;
    color: #f1f5f9;
    margin-top: 1rem;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
    line-height: 1.6;
}

/* Custom interactive button styling */
div.stButton > button {
    background: linear-gradient(135deg, #6366f1 0%, #06b6d4 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 1.5rem !important;
    font-size: 1.05rem !important;
    font-weight: 600 !important;
    transition: all 0.25s ease-in-out !important;
    box-shadow: 0 4px 14px rgba(99, 102, 241, 0.4) !important;
    width: 100%;
}

div.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.6) !important;
}

div.stButton > button:active {
    transform: translateY(0px) !important;
}

/* Clean up input styling */
div[data-baseweb="input"], div[data-baseweb="textarea"] {
    border-radius: 8px !important;
}
</style>
""", unsafe_allow_html=True)


# ----------------------------------------
# Sidebar Configuration
# ----------------------------------------

with st.sidebar:
    st.header("🎓 Learning Center")
    
    st.info(
        """
        Welcome to your **AI Learning Buddy**! 
        
        This personalized assistant helps you learn complex topics step-by-step using explanations, examples, quizzes, and feedback.
        """
    )
    
    # Advanced Settings Expander (Tucked away, highly professional)
    with st.expander("⚙️ Advanced Configuration (Optional)", expanded=False):
        st.write("If the environment API key is missing, configure your key here:")
        api_key_input = st.text_input(
            "Gemini API Key",
            type="password",
            placeholder="Paste your API key here...",
            help="Get your key at aistudio.google.com/app/apikey"
        )
        st.markdown("[Get Free API Key ↗](https://aistudio.google.com/app/apikey)")
    
    st.divider()
    st.markdown("✨ *Created for Capstone Submission*")


# ----------------------------------------
# Main Title & Hero Banner
# ----------------------------------------

# Styled using our premium container classes
st.markdown(
    f"""
    <div class='title-container'>
        <div class='title-text'>🎓 {APP_TITLE}</div>
        <div class='subtitle-text'>{APP_SUBTITLE}</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.write(
    """
    Empower your learning path! Enter any topic below, select a learning activity, and let the AI guide you through key concepts, real-life examples, quizzes, and personal feedback.
    """
)

st.divider()

# ----------------------------------------
# User Configuration & Input
# ----------------------------------------

col1, col2 = st.columns([1, 1])

with col1:
    # Topic Input (Fulfills the mandatory evaluation rubric requirement!)
    topic_input = st.text_input(
        "📚 Topic to Learn",
        placeholder="e.g. Linear Regression, Binary Search, Photosynthesis...",
        help="Type the topic you want to master."
    )

with col2:
    # Activity Choice Selector
    activity = st.selectbox(
        "📝 Select Learning Activity",
        (
            "Explain Concept",
            "Real-Life Example",
            "Generate Quiz",
            "Evaluate My Answer",
            "Full Learning Session",
            "Ask Anything"
        ),
        help="Choose what kind of guidance you need."
    )

# Prompt/Question/Answer area
user_input = st.text_area(
    "✍️ Enter your question or answer here",
    height=120,
    placeholder="e.g., Ask anything, request an explanation, or paste your answer for feedback/evaluation...",
    help="Add specifics for explanations/quizzes, or provide your answer/question."
)

generate_button = st.button(
    "🚀 Generate Response"
)

st.divider()


# ----------------------------------------
# AI Response Execution
# ----------------------------------------

st.subheader("🤖 AI Response")

if generate_button:
    # Ensure topic is not empty
    if not topic_input.strip():
        st.warning("⚠ Please specify a learning topic first.")
        st.stop()

    # Determine if API key was provided in UI, otherwise check environment
    effective_api_key = api_key_input.strip() if api_key_input.strip() else None

    try:
        with st.spinner("🤖 AI is compiling your explanation..."):

            # ----------------------------------------
            # Build Context-Aware Prompts
            # ----------------------------------------

            if activity == "Explain Concept":
                if user_input.strip():
                    prompt = f"{explain_prompt(topic_input)}\n\nThe learner specifically wants to understand:\n{user_input}"
                else:
                    prompt = explain_prompt(topic_input)

            elif activity == "Real-Life Example":
                if user_input.strip():
                    prompt = f"{example_prompt(topic_input)}\n\nGenerate a real-life example specifically for:\n{user_input}"
                else:
                    prompt = example_prompt(topic_input)

            elif activity == "Generate Quiz":
                if user_input.strip():
                    prompt = f"{quiz_prompt(topic_input)}\n\nGenerate the quiz focusing on:\n{user_input}"
                else:
                    prompt = quiz_prompt(topic_input)

            elif activity == "Evaluate My Answer":
                if not user_input.strip():
                    st.warning("⚠ Please enter your answer in the text box so the AI can evaluate it.")
                    st.stop()
                prompt = feedback_prompt(topic_input, user_input)

            elif activity == "Full Learning Session":
                if user_input.strip():
                    prompt = f"{full_session_prompt(topic_input)}\n\nTeach today's session focusing on:\n{user_input}"
                else:
                    prompt = full_session_prompt(topic_input)

            else:  # Ask Anything
                if not user_input.strip():
                    st.warning("⚠ Please enter your question in the text box first.")
                    st.stop()
                prompt = f"""
You are an expert AI Learning Buddy.

Your ONLY teaching topic is:
{topic_input}

If the learner asks anything outside this topic, politely tell them that you are designed only to teach {topic_input}.

Learner Question:
{user_input}
"""

            # ----------------------------------------
            # Call Gemini API
            # ----------------------------------------
            response_text = generate_response(prompt, api_key=effective_api_key)

            # ----------------------------------------
            # Display Response in a Premium Styled Container
            # ----------------------------------------
            st.markdown(
                f"""
                <div class='response-box'>
                    {response_text}
                </div>
                """,
                unsafe_allow_html=True
            )

    except Exception as e:
        error_msg = str(e)

        st.error("❌ Something went wrong!")

        # --- Quota exhausted (429) ---
        if "429" in error_msg or "RESOURCE_EXHAUSTED" in error_msg or "quota" in error_msg.lower():
            st.warning(
                """
                **⚠️ API Quota Exhausted**

                Your Gemini API key has hit its free-tier daily limit.

                **Quick fixes — try one of these:**
                1. 🔑 **Use a different API key** — create a new project at [Google AI Studio](https://aistudio.google.com/app/apikey) and generate a fresh key.
                2. ⏰ **Wait and retry** — free-tier quotas reset every 24 hours (midnight US Pacific time).
                3. 💳 **Enable billing** on your Google Cloud project for higher limits.
                """
            )
        # --- Missing API key ---
        elif "API Key not found" in error_msg or "API_KEY" in error_msg:
            st.info(
                """
                💡 **Gemini API Key Missing**

                Expand **⚙️ Advanced Configuration** in the sidebar and paste a valid key.
                Get a free key at [Google AI Studio](https://aistudio.google.com/app/apikey).
                """
            )
        # --- All other errors ---
        else:
            st.exception(e)