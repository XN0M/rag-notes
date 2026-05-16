# src/chain.py
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from src.config import *

PROMPT_TEMPLATE = """Bạn là trợ lý đọc tài liệu. Chỉ trả lời dựa vào context bên dưới.
Nếu không có thông tin, hãy nói "Tôi không tìm thấy thông tin này trong tài liệu."
Trả lời bằng tiếng Việt, ngắn gọn và rõ ràng.

Context:
{context}

Câu hỏi: {question}

Trả lời:"""

def build_chain(vectorstore):
    llm = ChatOllama(
        model=LLM_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0.1,
    )
    prompt = PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context", "question"]
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": TOP_K})

    def format_docs(docs):
        return "\n\n".join(d.page_content for d in docs)

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain