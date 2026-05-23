import streamlit as st
import anthropic
import csv
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# --- Sidebar ---
with st.sidebar:
    st.title("⚙️ Settings")
    language = st.radio("Language / 언어", ["English", "한국어"])
    st.divider()

    st.title("📊 Session Stats")
    log_file = "chat_log.csv"
    if os.path.exists(log_file):
        import pandas as pd
        df = pd.read_csv(log_file)
        st.metric("Total Conversations", len(df))
        st.metric("🔴 HIGH", len(df[df["risk_level"] == "HIGH"]))
        st.metric("🟡 MEDIUM", len(df[df["risk_level"] == "MEDIUM"]))
        st.metric("🟢 LOW", len(df[df["risk_level"] == "LOW"]))
    else:
        st.info("No data yet.")

# --- Main ---
st.title("🧠 Mental Health Triage Chatbot")
st.caption("AI-powered mental health support | Not a substitute for professional care")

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

    with st.chat_message("assistant"):
        with st.spinner("..." if language == "한국어" else "Thinking..."):
            response = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=1000,
                system=system_prompt,
                messages=st.session_state.messages
            )
            reply = response.content[0].text

            risk = "LOW"
            if "[RISK: HIGH]" in reply or "[RISK:HIGH]" in reply:
                risk = "HIGH"
            elif "[RISK: MEDIUM]" in reply or "[RISK:MEDIUM]" in reply:
                risk = "MEDIUM"

            display_reply = (reply
                .replace("[RISK: HIGH]", "")
                .replace("[RISK: MEDIUM]", "")
                .replace("[RISK: LOW]", "")
                .replace("[RISK:HIGH]", "")
                .replace("[RISK:MEDIUM]", "")
                .replace("[RISK:LOW]", "")
                .strip())

            st.write(display_reply)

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

    st.session_state.messages.append({"role": "assistant", "content": reply})

    file_exists = os.path.exists(log_file)
    with open(log_file, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "user_input", "ai_response", "risk_level", "language"])
        writer.writerow([datetime.now(), user_input, display_reply, risk, language])