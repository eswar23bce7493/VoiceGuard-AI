
import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="VoiceGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# Backend configuration
st.sidebar.title("⚙️ Settings")

API_URL = st.sidebar.text_input(
    "Backend URL",
    value="http://127.0.0.1:8000"
).strip().rstrip("/")

st.title("🛡️ VoiceGuard AI")
st.subheader("Unified Conversation Safety Audit System")

st.write(
    "AI-powered detection of sensitive information, "
    "policy violations and conversation risks."
)

# Backend health check
if st.sidebar.button("Check Backend Connection"):
    try:
        response = requests.get(
            API_URL + "/health",
            headers={"ngrok-skip-browser-warning": "true"},
            timeout=20
        )

        if response.status_code == 200:
            st.sidebar.success("Backend Connected")
        else:
            st.sidebar.error("Backend Not Healthy")

    except Exception as error:
        st.sidebar.error(f"Connection failed: {error}")

st.divider()

st.header("Conversation Audit")

conversation_id = st.text_input(
    "Conversation ID",
    value="VG_STREAMLIT_001"
)

number_of_messages = st.number_input(
    "Number of messages",
    min_value=1,
    max_value=10,
    value=3
)

messages = []

for i in range(int(number_of_messages)):
    st.markdown(f"**Message {i + 1}**")

    col1, col2 = st.columns([1, 3])

    with col1:
        sender = st.selectbox(
            "Sender",
            ["agent", "customer"],
            key=f"sender_{i}"
        )

    with col2:
        message_text = st.text_area(
            "Message text",
            key=f"message_{i}"
        )

    messages.append({
        "message_id": f"M{i + 1:03d}",
        "sender": sender,
        "text": message_text
    })

if st.button("🔍 Run Safety Audit", type="primary"):

    if not any(message["text"].strip() for message in messages):
        st.warning("Please enter at least one message.")

    else:
        payload = {
            "conversation_id": conversation_id,
            "messages": messages
        }

        try:
            with st.spinner("Analyzing conversation..."):

                response = requests.post(
                    API_URL + "/audit",
                    json=payload,
                    headers={
                        "ngrok-skip-browser-warning": "true"
                    },
                    timeout=120
                )

            if response.status_code == 200:
                result = response.json()

                st.success("Audit completed successfully!")

                st.header("Risk Analysis")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Risk Score",
                    result["risk_score"]
                )

                col2.metric(
                    "Risk Level",
                    result["risk_level"]
                )

                col3.metric(
                    "Total Findings",
                    len(result["findings"])
                )

                st.header("Audit Findings")

                if result["findings"]:
                    st.dataframe(
                        pd.DataFrame(result["findings"]),
                        use_container_width=True
                    )
                else:
                    st.info("No findings detected.")

                st.header("Redacted Conversation")

                for index, message in enumerate(
                    result["redacted_messages"]
                ):
                    st.write(f"**Message {index + 1}:**")
                    st.code(message)

                st.header("Invariant Check Results")

                checks = result["invariant_results"]

                for check in checks:
                    if check["passed"]:
                        st.success(f"✅ {check['name']} — PASS")
                    else:
                        st.error(f"❌ {check['name']} — FAIL")

            else:
                st.error(
                    f"Backend error: {response.status_code}"
                )
                st.write(response.text)

        except Exception as error:
            st.error(f"Audit request failed: {error}")

st.divider()

st.caption(
    "VoiceGuard AI | BERT + Rule-Based PII Detection "
    "| Policy Auditing | Risk Scoring"
)
