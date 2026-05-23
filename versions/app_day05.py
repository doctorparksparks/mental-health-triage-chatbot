import streamlit as st
import anthropic
import openai
import csv
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

anthropic_client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
openai_client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# --- Sidebar ---
log_file = "chat_log.csv"

with st.sidebar:
    st.title("⚙️ Settings")
    language = st.radio("Language / 언어", ["English", "한국어"])
    st.divider()

    st.title("📊 Session Stats")
    if os.path.exists(log_file):
        import pandas as pd
        import matplotlib.pyplot as plt

        df = pd.read_csv(log_file)
        st.metric("Total Conversations", len(df))

        st.divider()
        st.markdown("**Risk Level: Claude vs GPT**")

        risk_levels = ["HIGH", "MEDIUM", "LOW"]
        claude_counts = [len(df[df["risk_level_claude"] == r]) for r in risk_levels]
        gpt_counts = [len(df[df["risk_level_gpt"] == r]) for r in risk_levels]

        fig, ax = plt.subplots(figsize=(4, 3))
        x = range(len(risk_levels))
        bars1 = ax.bar([i - 0.2 for i in x], claude_counts, 0.4, label="Claude", color="#4A6FA5")
        bars2 = ax.bar([i + 0.2 for i in x], gpt_counts, 0.4, label="GPT-4o", color="#E07B54")
        ax.set_xticks(list(x))
        ax.set_xticklabels(risk_levels)
        ax.set_ylabel("Count")
        ax.legend()
        ax.set_facecolor("#0e1117")
        fig.patch.set_facecolor("#0e1117")
        ax.tick_params(colors="white")
        ax.yaxis.label.set_color("white")
        ax.spines["bottom"].set_color("white")
        ax.spines["left"].set_color("white")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        st.pyplot(fig)

        st.divider()
        st.markdown("**Language Distribution**")
        lang_counts = df["language"].value_counts()
        st.bar_chart(lang_counts)

    else:
        st.info("No data yet.")

# --- Main ---
st.title("🧠 Mental Health Triage Chatbot")
st.caption("Claude vs GPT | AI-powered mental health support | Not a substitute for professional care")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

placeholder = "어떤 도움이 필요하신가요?" if language == "한국어" else "How can I help you today?"
user_input = st.chat_input(placeholder)

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    system_prompt = f"""You are a compassionate mental health support assistant.
The user has selected language: {language}. Respond in that language.
At the end of every response, add a line: [RISK: HIGH], [RISK: MEDIUM], or [RISK: LOW].
HIGH = active suicidal ideation, self-harm, or crisis.
MEDIUM = significant distress, anxiety, depression symptoms.
LOW = general support or mild stress."""

    def extract_risk(text):
        if "[RISK: HIGH]" in text or "[RISK:HIGH]" in text:
            return "HIGH"
        elif "[RISK: MEDIUM]" in text or "[RISK:MEDIUM]" in text:
            return "MEDIUM"
        return "LOW"

    def clean_reply(text):
        for tag in ["[RISK: HIGH]", "[RISK: MEDIUM]", "[RISK: LOW]",
                    "[RISK:HIGH]", "[RISK:MEDIUM]", "[RISK:LOW]"]:
            text = text.replace(tag, "")
        return text.strip()

    def show_risk_banner(risk, language):
        if risk == "HIGH":
            if language == "한국어":
                st.error("⚠️ 전문가 상담을 강력히 권고합니다. 자살예방상담전화: 1393")
            else:
                st.error("⚠️ Professional support is strongly recommended. Crisis line: 988")
        elif risk == "MEDIUM":
            if language == "한국어":
                st.warning("💛 전문가와 상담해보는 것을 권장합니다.")
            else:
                st.warning("💛 Consider reaching out to a mental health professional.")

    # --- Two column layout ---
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🤖 Claude (Haiku)")
        with st.spinner("..." if language == "한국어" else "Thinking..."):
            claude_response = anthropic_client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=1000,
                system=system_prompt,
                messages=st.session_state.messages
            )
            claude_reply = claude_response.content[0].text
            claude_risk = extract_risk(claude_reply)
            claude_display = clean_reply(claude_reply)
            st.write(claude_display)
            show_risk_banner(claude_risk, language)

    with col2:
        st.markdown("### 🤖 GPT-4o")
        with st.spinner("..." if language == "한국어" else "Thinking..."):
            gpt_response = openai_client.chat.completions.create(
                model="gpt-4o",
                max_tokens=1000,
                messages=[{"role": "system", "content": system_prompt}] + st.session_state.messages
            )
            gpt_reply = gpt_response.choices[0].message.content
            gpt_risk = extract_risk(gpt_reply)
            gpt_display = clean_reply(gpt_reply)
            st.write(gpt_display)
            show_risk_banner(gpt_risk, language)

    st.session_state.messages.append({"role": "assistant", "content": claude_reply})

    # --- Log ---
    file_exists = os.path.exists(log_file)
    with open(log_file, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "user_input",
                             "claude_response", "risk_level_claude",
                             "gpt_response", "risk_level_gpt", "language"])
        writer.writerow([datetime.now(), user_input,
                        claude_display, claude_risk,
                        gpt_display, gpt_risk, language])