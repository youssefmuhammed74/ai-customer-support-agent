
import streamlit as st
import requests
import uuid

# FastAPI backend URL
API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Customer Support Agent")
st.caption("Your personal order support assistant")


# Initialize session state
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []


# Start a new conversation
if st.button("Start New Conversation"):
    st.session_state.thread_id = str(uuid.uuid4())
    st.session_state.messages = []
    st.rerun()


# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


st.divider()

st.subheader("Need more help?")

if st.button("Request Human Support"):

    try:
        response = requests.post(
            "http://127.0.0.1:8000/handoff",
            json={
                "thread_id": st.session_state.thread_id,
                "reason": "Customer requested human assistance"
            },
            timeout=15
        )

        response.raise_for_status()

        ticket = response.json()["ticket"]

        st.success(
            f"Support ticket #{ticket['ticket_id']} created successfully!"
        )

    except requests.exceptions.RequestException as error:
        st.error(f"Could not create support ticket: {error}")

# Get user input
user_input = st.chat_input("Ask about your order...")


if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Contacting AI support..."):

            try:
                response = requests.post(
                    API_URL,
                    json={
                        "message": user_input,
                        "thread_id": st.session_state.thread_id
                    },
                    timeout=90
                )

                response.raise_for_status()

                answer = response.json()["answer"]

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.exceptions.ConnectionError:
                st.error(
                    "Cannot connect to the backend. "
                    "Make sure FastAPI is running."
                )

            except requests.exceptions.Timeout:
                st.error("The request timed out. Please try again.")

            except requests.exceptions.RequestException as error:
                st.error(f"API request failed: {error}")
