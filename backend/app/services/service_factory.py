"""
服务工厂类
统一管理所有服务实例，实现单例模式
"""
from app.services.llm.qwen_service import get_llm
from app.services.embedding.embedding_service import get_embeddings
from app.services.vector.qdrant_service import QdrantVectorStore
from app.services.vector.milvus_service import MilvusVectorStore
from app.services.graph.neo4j_service import Neo4jService
from langchain.llms.base import LLM
from langchain.embeddings.base import Embeddings
from config.settings import settings


class ServiceFactory:
    """
    服务工厂类
    统一管理所有服务实例，实现单例模式
    
    该类使用类变量存储服务实例，确保每个服务在应用中只有一个实例
    提供静态方法获取各种服务实例
    """
    
    # 服务实例缓存
    _llm_instance = None
    _embeddings_instance = None
    _vector_store_instance = None
    _neo4j_service_instance = None
    
    @classmethod
    def get_llm(cls) -> LLM:
        """
        获取大模型实例
        实现单例模式，首次调用时创建实例，后续直接返回缓存的实例
        
        Returns:
            LLM: 大模型实例
        """
        if cls._llm_instance is None:
            cls._llm_instance = get_llm()
        return cls._llm_instance
    
    @classmethod
    def get_embeddings(cls) -> Embeddings:
        """
        获取Embedding实例
        实现单例模式，首次调用时创建实例，后续直接返回缓存的实例
        
        Returns:
            Embeddings: Embedding实例
        """
        if cls._embeddings_instance is None:
            cls._embeddings_instance = get_embeddings()
        return cls._embeddings_instance
    
    @classmethod
    def get_vector_store(cls):
        """
        获取向量存储实例
        根据配置选择使用Qdrant或Milvus
        实现单例模式，首次调用时创建实例，后续直接返回缓存的实例
        
        Returns:
            向量存储实例，QdrantVectorStore或MilvusVectorStore
        """
        if cls._vector_store_instance is None:
            embeddings = cls.get_embeddings()
            if settings.VECTOR_DB_TYPE == "milvus":
                cls._vector_store_instance = MilvusVectorStore(embedding=embeddings)
            else:
                cls._vector_store_instance = QdrantVectorStore(embedding=embeddings)
        return cls._vector_store_instance
    
    @classmethod
    def get_neo4j_service(cls) -> Neo4jService:
        """
        获取Neo4j服务实例
        实现单例模式，首次调用时创建实例，后续直接返回缓存的实例
        
        Returns:
            Neo4jService: Neo4j服务实例
        """
        if cls._neo4j_service_instance is None:
            cls._neo4j_service_instance = Neo4jService()
        return cls._neo4j_service_instance
    
    @classmethod
    def close_all(cls):
        """
        关闭所有服务
        释放资源，在应用关闭时调用
        """
        if cls._neo4j_service_instance:
            cls._neo4j_service_instance.close()