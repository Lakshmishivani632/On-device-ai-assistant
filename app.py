import streamlit as st

from rag import answer, load_index

st.title("Ask your document")
st.caption("Runs fully on this laptop. No cloud, no paid API.")

index = st.cache_resource(load_index)()
question = st.text_input("Type your question")

if question:
    with st.spinner("Reading the document..."):
        text, sources, seconds = answer(question, *index)
    st.write(text)
    st.caption(f"Response time: {seconds:.1f} s")
    st.subheader("Passages used")
    for page, passage in sources:
        with st.expander(f"Page {page}"):
            st.write(passage)
