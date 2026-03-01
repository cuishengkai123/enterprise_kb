from langchain_openai import ChatOpenAI
from langchain_community.embeddings import DashScopeEmbeddings
from app.config import settings
from rag.vectorstore import  get_vectorstore
def get_llm(): # 配置一个大语言模型
    return ChatOpenAI(
        base_url=settings.qianwen_base_url,
        model=settings.qianwen_model_name,
        api_key=settings.qianwen_api_key,
        temperature=0.2,
        streaming=True,
    )
def get_embeddings(): #配置一个嵌入式大模型
    return DashScopeEmbeddings(
        model = settings.qianwen_embedding_model_name,
        dashscope_api_key=settings.qianwen_api_key,
    )
def get_vs():
    return get_vectorstore(get_embeddings())

if __name__ == "__main__":
    resp = get_llm().invoke("你是谁?")
    print(resp.content)


