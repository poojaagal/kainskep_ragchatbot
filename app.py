import streamlit as st
from rag_chain import get_rag_chain
from sql_handler import run_sql_query
from intent_router import classify_intent

# --------------------------------------------------
# Page config (MUST be first Streamlit command)
# --------------------------------------------------
st.set_page_config(
    page_title="Hybrid SQL + RAG Chatbot",
    layout="wide"
)

st.title("MY PERSONAL CHATBOT")

# --------------------------------------------------
# Initialize session state
# --------------------------------------------------
if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = get_rag_chain()

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------------------------
# Display chat history
# --------------------------------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --------------------------------------------------
# SINGLE chat input (ONLY ONCE)
# --------------------------------------------------
user_input = st.chat_input(
    "Ask about orders, customers, revenue...",
    key="main_chat_input"
)

# --------------------------------------------------
# Handle user input
# --------------------------------------------------
if user_input:
    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    intent = classify_intent(user_input)

    with st.chat_message("assistant"):
        if intent != "rag":
            result = run_sql_query(intent)
            answer = (
                f"Here are the results:\n\n{result}"
                if result else
                "No data found."
            )
        else:
            response = st.session_state.rag_chain.invoke(
                {"question": user_input}
            )
            answer = response["answer"]

        st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

