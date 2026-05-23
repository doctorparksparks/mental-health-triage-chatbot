import streamlit as st
import anthropic
import csv
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

st.title("🧠 Mental Health Triage Chatbot")
st.caption("Supports Korean and English")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("How can I help you today?")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=1000,
                system="""You are a compassionate mental health support assistant.
Respond empathetically in the same language the user writes in (Korean or English).
At the end of every response, add a line starting with [RISK:] followed by LOW, MEDIUM, or HIGH.
HIGH = active suicidal ideation, self-harm, or crisis. MEDIUM = significant distress. LOW = general support.""",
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
                st.error("⚠️ Professional support is strongly recommended.\nKorea: 1393 | US: 988")
            elif risk == "MEDIUM":
                st.warning("💛 If things feel overwhelming, please consider reaching out to a professional.")

    st.session_state.messages.append({"role": "assistant", "content": reply})

    log_file = "chat_log.csv"
    file_exists = os.path.exists(log_file)
    with open(log_file, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "user_input", "ai_response", "risk_level"])
        writer.writerow([datetime.now(), user_input, display_reply, risk])