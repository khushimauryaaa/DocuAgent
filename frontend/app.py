
import streamlit as st
import tempfile
import os

from backend.ingestion import process_document
from backend.vector_store.search_engine import search_documents
from backend.rag.answer_generator import generate_answer


st.set_page_config(
    page_title="DocuAgent",
    page_icon="📄",
    layout="wide"
)

st.title("📄 DocuAgent")
st.subheader("Your AI-Powered Document Assistant")

st.write(
    "Upload your PDF documents and ask questions "
    "to get intelligent answers."
)

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if "processed_file" not in st.session_state:
    st.session_state.processed_file = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")

    file_key = f"{uploaded_file.name}_{uploaded_file.size}"

    if st.session_state.processed_file != file_key:

        with st.spinner("Processing your document..."):

            temp_path = None

            try:
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:
                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                process_document(temp_path)

                st.session_state.processed_file = file_key
                st.session_state.messages = []

                st.success("Document processed successfully!")

            except Exception as error:
                st.error(f"Processing failed: {error}")

            finally:
                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

    if st.session_state.processed_file == file_key:

        st.success("Your document is ready for questions!")

        # Display previous chat messages
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        question = st.chat_input(
            "Ask something about your document..."
        )

        if question:

            st.session_state.messages.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner("Finding answers..."):

                    try:
                        results = search_documents(
                            question,
                            top_k=3
                        )

                        context = "\n\n".join(
                            f"[Page {result['page_number']}]\n"
                            f"{result['text']}"
                            for result in results
                        )

                        answer = generate_answer(
                            question,
                            context
                        )

                        st.markdown(answer)

                        source_pages = sorted(set(
                            result["page_number"]
                            for result in results
                        ))

                        st.caption(
                            "Source pages: "
                            + ", ".join(map(str, source_pages))
                        )

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer
                        })

                    except Exception as error:
                        st.error(f"Unable to generate answer: {error}")

else:
    st.info("Please upload a PDF to start chatting.")
