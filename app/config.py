#这个文件用于项目中所有软件的统一配置

from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv() # 读取操作系统中的环境变量

class Settings(BaseModel): #BaseModel后续会转换为json字典
    qianwen_base_url: str = os.getenv("QIANWEN_BASE_URL", 'https://dashscope.aliyuncs.com/compatible-mode/v1')
    qianwen_api_key: str = os.getenv("QIANWEN_API_KEY", "sk-d259b1addbe34a95910cfa1c46a9ec6b")
    qianwen_model_name: str = os.getenv("QIANWEN_MODEL_NAME", 'qwen-plus')
    qianwen_embedding_model_name: str = os.getenv("QIANWEN_EMBEDDING_MODEL_NAME", "text-embedding-v3")
    chroma_dir:str = os.getenv("CHROMA_DIR","./data/chroma")
    chroma_host:str = os.getenv("CHROMA_HOST","localhost")
    chroma_port:str = os.getenv("CHROMA_PORT","8000")
    collection_name:str = os.getenv("COLLECT_NAME","knowledge_base")
    chunk_size:int = int(os.getenv("CHUNK_SIZE","800"))
    chunk_overlap:int = int(os.getenv("CHUNK_OVERLAP","120"))

settings = Settings()