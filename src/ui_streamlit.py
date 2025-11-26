import streamlit as st
from rag_chain import get_rag_chain

st.set_page_config(page_title="RAG Book QA", page_icon="📚")

st.title("📚 Chat with your PDF")
st.caption("Powered by LangChain, Qdrant & GPT-4o-mini")


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about the document..."):

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("Thinking...")

        try:
            chain = get_rag_chain()
            response = chain.invoke({"input": prompt})

            answer = response["answer"]
            sources = response["context"]

            message_placeholder.markdown(answer)

            with st.expander("View Source Chunks"):
                for i, doc in enumerate(sources):
                    st.markdown(f"**Chunk {i + 1}:**")
                    st.info(doc.page_content)
                    st.divider()


            st.session_state.messages.append({"role": "assistant", "content": answer})

        except Exception as e:
            message_placeholder.error(f"Error: {e}")