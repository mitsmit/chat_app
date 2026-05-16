import streamlit as st
from langchain_openai.chat_models import ChatOpenAI

st.set_page_config(page_title="🦜 Quickstart App", layout="centered")
st.title("🦜🔗 Quickstart App")

openai_api_key = st.sidebar.text_input("OpenAI API Key", type="password")


def generate_response(input_text: str) -> str:
    model = ChatOpenAI(temperature=0.7, api_key=openai_api_key)
    response = model.invoke(input_text)
    return response.content          # extract text from AIMessage


with st.form("my_form"):
    text = st.text_area(
        "Enter text:",
        "What can I ask to you ?",
    )
    submitted = st.form_submit_button("Submit", use_container_width=True)

# Validation and response outside the form so they render cleanly
if submitted:
    if not openai_api_key.startswith("sk-"):
        st.warning("Please enter your OpenAI API key in the sidebar.", icon="⚠️")
    else:
        with st.spinner("Thinking…"):
            answer = generate_response(text)

        st.markdown("---")
        st.markdown("#### 💬 Response")
        st.markdown(answer)           # renders markdown, bullet lists, bold, etc.
