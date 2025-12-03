import pathlib
import pytest

from multi_doc_chat.src.document_chat.retrieval import ConversationalRAG
from exception.custom_exception import DocumentPortalException
import os


def test_conversationalrag_error_handling(tmp_dirs, stub_model_loader):
    rag = ConversationalRAG(session_id="session_20251203_150306_92083185")
    with pytest.raises(DocumentPortalException):
        print(f"Current dir: {os.getcwd()}")
        rag.load_retriever_from_faiss(index_path="faiss_index/session_20251203_150306_92083185", k=5, index_name=os.getenv("FAISS_INDEX_NAME", "index"))
        rag.invoke("hello")
    with pytest.raises(DocumentPortalException):
        rag.load_retriever_from_faiss(index_path="faiss_index/does_not_exist")