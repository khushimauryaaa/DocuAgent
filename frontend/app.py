

import streamlit as st
import tempfile
import os
import uuid
import hashlib

from backend.ingestion import process_document
from backend.vector_store.search_engine import search_documents
from backend.rag.answer_generator import generate_answer


# Page Configuration
st.set_page_config(
    page_title="DocuAgent",
    page_icon="📄",
    layout="wide"
)

st.title("📄 DocuAgent")
st.subheader("Your AI-Powered Document Assistant")

st.write(
    "Upload your PDF document and ask questions "
    "to get intelligent answers."
)


# Single PDF uploader
uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)


# Initialize session state
if "processed_file" not in st.session_state:
    st.session_state.processed_file = None

if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# Process uploaded PDF
if uploaded_file:

    st.success(f"Uploaded: {uploaded_file.name}")

    file_content = uploaded_file.getvalue()

    file_key = hashlib.sha256(file_content).hexdigest()

    # Process only if a new PDF is uploaded
    if st.session_state.processed_file != file_key:

        new_document_id = uuid.uuid4().hex

        st.session_state.document_id = None
        st.session_state.processed_file = None
        st.session_state.messages = []

        with st.spinner("Processing your document..."):

            temp_path = None

            try:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(file_content)
                    temp_path = temp_file.name

                process_document(
                    temp_path,
                    document_id=new_document_id
                )

                st.session_state.document_id = new_document_id
                st.session_state.processed_file = file_key

                st.success("Document processed successfully!")

            except Exception as error:

                st.error(f"Processing failed: {error}")

            finally:

                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

    # Chat interface
    if st.session_state.document_id:

        st.success("Your document is ready for questions!")

        # Display previous messages
        for message in st.session_state.messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Accept user question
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

                        # Search relevant document chunks
                        results = search_documents(
                            question,
                            document_id=st.session_state.document_id,
                            top_k=3
                        )

                        context = "\n\n".join(
                            f"[Page {result['page_number']}]\n"
                            f"{result['text']}"
                            for result in results
                        )

                        if not context:

                            answer = (
                                "The document does not contain "
                                "enough relevant information "
                                "to answer this question."
                            )

                            source_pages = []

                        else:

                            # Generate AI answer
                            answer = generate_answer(
                                question,
                                context
                            )

                            source_pages = sorted(set(
                                result["page_number"]
                                for result in results
                            ))

                        st.markdown(answer)

                        # Display source pages
                        if source_pages:

                            st.caption(
                                "Source pages: "
                                + ", ".join(map(str, source_pages))
                            )

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer
                        })

                    except Exception as error:

                        st.error(
                            f"Unable to generate answer: {error}"
                        )

else:

    st.info("Please upload a PDF to start chatting.")
