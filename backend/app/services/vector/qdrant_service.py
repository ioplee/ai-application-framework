"""
Qdrant向量存储服务
提供基于Qdrant的向量存储功能
"""
from langchain.vectorstores import Qdrant
from langchain.embeddings.base import Embeddings
from langchain.schema import Document
from typing import List, Optional
from config.settings import settings


class QdrantVectorStore:
    """
    Qdrant向量存储服务类
    封装Qdrant向量数据库的操作，提供添加文档和搜索功能
    """
    
    def __init__(self, embedding: Embeddings):
        """
        初始化Qdrant向量存储服务
        创建Qdrant实例并连接到向量数据库
        
        Args:
            embedding: Embedding实例，用于文本向量化
        """
        self.embedding = embedding
        self.url = settings.QDRANT_URL
        self.collection_name = settings.QDRANT_COLLECTION
        self.qdrant = self._get_store()
    
    def _get_store(self) -> Qdrant:
        """
        获取Qdrant向量存储实例
        创建并返回Qdrant实例
        
        Returns:
            Qdrant: Qdrant向量存储实例
        """
        # 创建Qdrant实例
        qdrant = Qdrant.from_existing_collection(
            embedding=self.embedding,
            collection_name=self.collection_name,
            url=self.url
        )
        return qdrant
    
    def add_documents(self, documents: List[Document]) -> List[str]:
        """
        添加文档到向量存储
        将文档转换为向量并存储到Qdrant
        
        Args:
            documents: 文档列表，每个文档包含内容和元数据
            
        Returns:
            List[str]: 文档ID列表
        """
        # 添加文档到Qdrant
        ids = self.qdrant.add_documents(documents)
        return ids
    
    def similarity_search(
        self,
        query: str,
        k: int = 3,
        filter: Optional[dict] = None
    ) -> List[Document]:
        """
        相似性搜索
        根据查询文本搜索最相似的文档
        
        Args:
            query: 查询文本
            k: 返回结果数量，默认3
            filter: 过滤条件，默认None
            
        Returns:
            List[Document]: 搜索结果列表
        """
        # 执行相似性搜索
        results = self.qdrant.similarity_search(
            query=query,
            k=k,
            filter=filter
        )
        return results
    
    def get_store(self) -> Qdrant:
        """
        获取向量存储实例
        返回内部的Qdrant实例
        
        Returns:
            Qdrant: Qdrant向量存储实例
        """
        return self.qdrant