import streamlit as st

st.set_page_config(
    page_title="AI Model Comparison",
    layout="wide"
)

st.title(" Multi-Model AI Comparison")

question = st.text_area(
    "Enter your question",
    placeholder="Ask anything..."
)

models = [
    "GPT-4o Mini",
    "Claude 3 Haiku",
    "Llama 3.1",
    "Gemini"
]

st.write("### Models")
for model in models:
    st.checkbox(model, value=True, disabled=True)

if st.button("Compare"):

    if not question.strip():
        st.warning("Please enter a question.")
    else:

        cols = st.columns(4)

        for i, model in enumerate(models):
            with cols[i]:
                st.subheader(model)

                st.metric("Latency", "0.8s")
                st.metric("Cost", "$0.00001")

                st.info(
                    f"Sample response from {model} for:\n\n{question}"
                )