import streamlit as st
from groq import Groq
from google import genai

# 1. Clean Mobile-First Page Setup
st.set_page_config(page_title="AI Vibe & Roast Studio", page_icon="🔥", layout="centered")
st.title("🔥 AI Vibe, Roast & Reply Studio")
st.caption("Get brutally roasted, upgrade your Instagram bio, or craft the ultimate text reply!")

# 2. Connect AI Engines Safely via Secrets
groq_client = Groq(api_key=st.secrets["GROQ_API_KEY"])
gemini_client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

def ask_ai(prompt_text):
    """Auto-selects an active Groq model and falls back to Gemini if busy."""
    try:
        models = [
            m.id for m in groq_client.models.list().data
            if "whisper" not in m.id and "guard" not in m.id and "tts" not in m.id
        ]
        active_model = models[0] if models else "llama-3.1-8b-instant"
        chat = groq_client.chat.completions.create(
            messages=[{"role": "user", "content": prompt_text}],
            model=active_model
        )
        return chat.choices[0].message.content
    except Exception:
        try:
            res = gemini_client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt_text
            )
            return res.text
        except Exception as err:
            return f"⚠️ AI is catching its breath! Try again in 5 seconds. ({err})"

# 3. Three Fun Tabs
tab1, tab2, tab3 = st.tabs(["🔥 Roast My Bio", "💬 Smooth Reply / Rizz", "🎬 Viral Reel Hook"])

# --- TAB 1: ROAST & UPGRADE BIO ---
with tab1:
    bio_text = st.text_area("Paste your Instagram Bio, WhatsApp About, or LinkedIn headline:", placeholder="e.g., Cake murder on 12th Aug 🎂 | Cricket lover | Attitude depends on you 😎")
    col1, col2 = st.columns(2)
    comedian_style = col1.selectbox("Roast Style:", ["Indian Stand-Up Comedian 😂", "Savage Gen-Z Friend 💀", "Gordon Ramsay 👨‍🍳"])
    lang1 = col2.selectbox("Language:", ["Hinglish", "English", "Gujarati"], key="l1")

    if st.button("🔥 Roast & Fix My Bio!", use_container_width=True):
        if bio_text.strip():
            with st.spinner("Cooking up a brutal roast..."):
                prompt = (
                    f"Act like a {comedian_style}. First, give a hilarious, witty roast of this social media bio: '{bio_text}'. "
                    f"Keep it fun and non-offensive. Then, give 3 genuinely cool, high-status upgraded versions of their bio. "
                    f"Write in {lang1}."
                )
                st.markdown(ask_ai(prompt))
        else:
            st.warning("Paste a bio or line first!")

# --- TAB 2: SMART TEXT REPLY / RIZZ ---
with tab2:
    incoming_msg = st.text_area("Paste the message you received:", placeholder="e.g., 'Hey, what are you doing this weekend?' or 'Why didn't you reply yesterday?'")
    col3, col4 = st.columns(2)
    context = col3.selectbox("Who sent it?", ["Crush / Date 😍", "Best Friend 🤝", "Angry Group Member 😅", "Networking / Senior 💼"])
    lang2 = col4.selectbox("Language:", ["Hinglish", "English", "Gujarati"], key="l2")

    if st.button("⚡ Generate 3 Killer Replies", use_container_width=True):
        if incoming_msg.strip():
            with st.spinner("Crafting your replies..."):
                prompt = (
                    f"The user received this text from their {context}: '{incoming_msg}'. "
                    f"Give 3 ready-to-copy text replies in {lang2}: "
                    f"1) Smooth & Charming, 2) Funny & Witty, 3) Short & Savage. Keep them natural like real WhatsApp/Instagram texts."
                )
                st.markdown(ask_ai(prompt))
        else:
            st.warning("Paste a message first!")

# --- TAB 3: VIRAL REEL IDEA & HOOK ---
with tab3:
    reel_topic = st.text_input("What is your Reel or YouTube Short about?", placeholder="e.g., Nightout in Surat, New phone unboxing, Coding life")
    lang3 = st.selectbox("Language:", ["Hinglish", "English", "Gujarati"], key="l3")

    if st.button("🎬 Write Viral Script", use_container_width=True):
        if reel_topic.strip():
            with st.spinner("Writing your viral script..."):
                prompt = (
                    f"Write a high-retention 30-second Instagram Reel script about '{reel_topic}' in {lang3}. "
                    f"Include: 3 scroll-stopping 3-second opening hooks, the exact spoken script, camera angle tips, and 5 trending hashtags."
                )
                st.markdown(ask_ai(prompt))
        else:
            st.warning("Enter a Reel topic first!")
