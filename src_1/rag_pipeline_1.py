from langchain_chains import RetrievalQA

from src_1.llm_1 import load_llm

def create_rag_chain(db):

    llm = load_llm()

    retriever = db.as_retriever()

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever
    )

    return qa_chain