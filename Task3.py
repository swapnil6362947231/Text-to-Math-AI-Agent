
# TASK 3: SESSION STATE FOR APPLICATION

import streamlit as st
from Task2 import ask_math_question

# -----------------------------------
# 1. Streamlit Page Configuration
# -----------------------------------

st.set_page_config(
    page_title="Text-to-Math Agent",
    page_icon="🧮",
    layout="centered"
)

# -----------------------------------
# 2. Application Title
# -----------------------------------

st.title("🧮 Text-to-Math AI Agent")

st.write(
    "Ask mathematical questions and get answers "
    "using an AI Agent, Calculator and Algebra Solver."
)

st.divider()

# -----------------------------------
# 3. Initialize Session State
# -----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = ""

# -----------------------------------
# 4. Sidebar
# -----------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    st.write("**AI Model:** Qwen 2.5:3B")
    st.write("**Framework:** LangChain")
    st.write("**LLM:** Ollama")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.chat_history = ""

        st.rerun()

    st.caption("Text-to-Math AI Agent")

# -----------------------------------
# 5. Display Previous Conversation
# -----------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# -----------------------------------
# 6. Get User Input
# -----------------------------------

question = st.chat_input(
    "Enter your math question..."
)

# -----------------------------------
# 7. Process User Question
# -----------------------------------

if question:

    # Display user question
    with st.chat_message("user"):

        st.markdown(question)

    # Save user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Get previous conversation
    previous_history = st.session_state.chat_history

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("🤖 Thinking and calculating..."):

            try:

                answer = ask_math_question(
                    question,
                    previous_history
                )

                st.markdown(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                # Update conversation history
                st.session_state.chat_history += (
                    f"\nUser: {question}\n"
                    f"Assistant: {answer}\n"
                )

            except Exception as e:

                st.error(f"Error: {e}")

