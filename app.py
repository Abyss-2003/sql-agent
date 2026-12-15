import streamlit as st

from sql_agent import answer

st.title("SQL Agent")
st.write("Ask a question about the music store database in plain English.")

question = st.text_input("Your question")

MAX_QUESTIONS = 10

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Ask") and question:
    if st.session_state.count >= MAX_QUESTIONS:
        st.warning("Question limit reached for this session. Refresh the page to start again.")
        st.stop()
    st.session_state.count += 1
    with st.spinner("Thinking..."):
        out = answer(question)

    st.write(out["answer"])

    if out["sql"] != "REFUSE":
        st.code(out["sql"], language="sql")

    if isinstance(out["rows"], list) and out["rows"]:
        st.dataframe(out["rows"])

    st.caption(f"Attempts used: {out['attempts']}")