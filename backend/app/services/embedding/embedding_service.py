"""
Embedding服务
提供文本嵌入功能，用于生成文本向量
"""
from langchain.embeddings.base import Embeddings
from typing import List, Dict, Any
import requests
from config.settings import settings


class LocalEmbeddings(Embeddings):
    """
    本地Embedding服务封装类
    继承自LangChain的Embeddings基类，实现本地Embedding模型的调用
    """
    
    # 模型参数
    embedding_url: str = settings.EMBEDDING_API_URL
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        为文档列表生成嵌入向量
        实现Embeddings基类的抽象方法
        
        Args:
            texts: 文档文本列表
            
        Returns:
            List[List[float]]: 嵌入向量列表
        """
        # 构建请求参数
        data = {
            "texts": texts
        }
        
        # 发送请求到本地Embedding API
        response = requests.post(
            self.embedding_url,
            json=data,
            timeout=30
        )
        
        # 处理响应
        response.raise_for_status()  # 检查请求是否成功
        result = response.json()
        
        # 返回嵌入向量
        return result.get("embeddings", [])
    
    def embed_query(self, text: str) -> List[float]:
        """
        为单个查询文本生成嵌入向量
        实现Embeddings基类的抽象方法
        
        Args:
            text: 查询文本
            
        Returns:
            List[float]: 嵌入向量
        """
        # 调用embed_documents方法处理单个文本
        return self.embed_documents([text])[0]
    
    @property
    def _identifying_params(self) -> Dict[str, Any]:
        """
        识别参数
        用于LangChain日志和跟踪
        
        Returns:
            Dict[str, Any]: 服务识别参数
        """
        return {"embedding_url": self.embedding_url}


def get_embeddings() -> Embeddings:
    """
    获取Embedding实例
    创建并返回LocalEmbeddings实例
    
    Returns:
        Embeddings: LocalEmbeddings实例
    """
    return LocalEmbeddings()