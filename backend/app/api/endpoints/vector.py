"""
向量存储API端点
处理与向量数据库相关的接口，包括添加文档和搜索文档
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.services.service_factory import ServiceFactory

# 创建路由器
router = APIRouter()


class DocumentRequest(BaseModel):
    """
    文档请求模型
    定义添加文档接口的请求参数
    """
    content: str  # 文档内容
    metadata: dict = {}  # 文档元数据


class SearchRequest(BaseModel):
    """
    搜索请求模型
    定义搜索文档接口的请求参数
    """
    query: str  # 搜索查询
    k: int = 3  # 返回结果数量


class DocumentResponse(BaseModel):
    """
    文档响应模型
    定义搜索结果的格式
    """
    content: str  # 文档内容
    metadata: dict  # 文档元数据


@router.post("/add", response_model=List[str])
async def add_documents(documents: List[DocumentRequest]):
    """
    添加文档到向量存储
    将文档内容转换为向量并存储到向量数据库
    
    Args:
        documents: 文档列表，包含内容和元数据
        
    Returns:
        文档ID列表
        
    Raises:
        HTTPException: 当API调用失败时抛出
    """
    try:
        # 获取向量存储实例
        vector_store = ServiceFactory.get_vector_store()
        
        # 转换为LangChain文档格式
        langchain_docs = []
        for doc in documents:
            from langchain.schema import Document
            langchain_docs.append(Document(
                page_content=doc.content,
                metadata=doc.metadata
            ))
        
        # 添加到向量存储
        ids = vector_store.add_documents(langchain_docs)
        return ids
    except Exception as e:
        # 捕获并抛出异常
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/search", response_model=List[DocumentResponse])
async def search_documents(request: SearchRequest):
    """
    搜索相似文档
    根据查询文本搜索最相似的文档
    
    Args:
        request: 搜索请求参数，包含查询文本和返回数量
        
    Returns:
        搜索结果列表，包含文档内容和元数据
        
    Raises:
        HTTPException: 当API调用失败时抛出
    """
    try:
        # 获取向量存储实例
        vector_store = ServiceFactory.get_vector_store()
        
        # 搜索相似文档
        results = vector_store.similarity_search(request.query, k=request.k)
        
        # 转换为响应格式
        response_docs = []
        for doc in results:
            response_docs.append(DocumentResponse(
                content=doc.page_content,
                metadata=doc.metadata
            ))
        
        return response_docs
    except Exception as e:
        # 捕获并抛出异常
        raise HTTPException(status_code=500, detail=str(e))