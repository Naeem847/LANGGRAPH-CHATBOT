# import sreamlit as st
# from logging import CONFIG
import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage
# st.session_state->dict->

def get_text(content) -> str:
    """Return plain text whether content is a string or a list of blocks."""
    if isinstance(content, str):
        return content
    return "".join(
        block.get("text", "") if isinstance(block, dict) else str(block)
        for block in content
        if not isinstance(block, dict) or block.get("type") == "text"
    )

CONFIG={'configurable':{'thread_id':'thread-1'}}

if 'messages_history' not in st.session_state:
    st.session_state['messages_history'] = []

# loaading the conversation history

for message in st.session_state['messages_history']:
    with st.chat_message(message["role"]):
         st.text(message["content"])

user_input = st.chat_input('Type here')

if user_input:
    # first add the message to the messages history

    st.session_state['messages_history'].append({"role": "user", "content": user_input})

    with st.chat_message('user'):
        st.text(user_input)

    response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]},config=CONFIG)
    ai_message = get_text(response['messages'][-1].content)
    # ai_message = response['messages'][-1].content
    st.session_state['messages_history'].append({"role": "assistant", "content": ai_message})

    with st.chat_message('assistant'):

        st.text(ai_message)