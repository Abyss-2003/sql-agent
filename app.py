import streamlit as st

from sql_agent import answer

st.title("SQL Agent")
st.write("Ask a question about the music store database in plain English.")

question = st.text_input("Your question")

if st.button("Ask") and question:
    with st.spinner("Thinking..."):
        out = answer(question)

    st.write(out["answer"])

    if out["sql"] != "REFUSE":
        st.code(out["sql"], language="sql")

    if isinstance(out["rows"], list) and out["rows"]:
        st.dataframe(out["rows"])

    st.caption(f"Attempts used: {out['attempts']}")