"""
配置文件
管理应用所有配置项，支持从环境变量和配置文件加载
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """
    应用配置类
    定义所有配置项及其默认值
    """
    # 应用配置
    APP_NAME: str = "AI Application Framework"
    APP_VERSION: str = "1.0.0"
    BACKEND_PORT: int = 8000
    
    # 模型配置
    LLM_MODEL_NAME: str = "qwen2.5"
    LLM_API_URL: str = "http://localhost:8000/v1"
    
    # 向量数据库配置
    VECTOR_DB_TYPE: str = "qdrant"  # qdrant 或 milvus
    # Qdrant配置
    QDRANT_URL: str = "http://localhost:6333"
    QDRANT_COLLECTION: str = "documents"
    QDRANT_PORT: int = 6333
    QDRANT_GRPC_PORT: int = 6334
    # Milvus配置
    MILVUS_HOST: str = "localhost"
    MILVUS_PORT: int = 19530
    MILVUS_COLLECTION: str = "documents"
    MILVUS_USER: str = ""
    MILVUS_PASSWORD: str = ""
    MILVUS_SECURITY: bool = False
    
    # 图数据库配置
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "password"
    NEO4J_HTTP_PORT: int = 7474
    NEO4J_BOLT_PORT: int = 7687
    
    # Embedding配置
    EMBEDDING_MODEL: str = "BAAI/bge-large-zh-v1.5"
    
    # 前端配置
    FRONTEND_PORT: int = 3000
    API_BASE_URL: str = "http://localhost:8000/api"
    
    class Config:
        """配置类的配置"""
        env_file = [".env", "/app/config/.env"]  # 配置文件路径
        case_sensitive = True  # 大小写敏感


# 创建配置实例
settings = Settings()