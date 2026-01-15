"""
图数据库API端点
处理与Neo4j图数据库相关的接口
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
from app.services.service_factory import ServiceFactory

# 创建路由器
router = APIRouter()


class NodeRequest(BaseModel):
    """
    节点请求模型
    定义创建节点接口的请求参数
    """
    label: str  # 节点标签
    properties: Dict[str, Any]  # 节点属性


class RelationshipRequest(BaseModel):
    """
    关系请求模型
    定义创建关系接口的请求参数
    """
    start_id: int  # 起始节点ID
    end_id: int  # 结束节点ID
    relationship_type: str  # 关系类型
    properties: Dict[str, Any] = {}  # 关系属性


class QueryRequest(BaseModel):
    """
    查询请求模型
    定义执行Cypher查询接口的请求参数
    """
    query: str  # Cypher查询语句
    parameters: Dict[str, Any] = {}  # 查询参数


@router.post("/node", response_model=Dict[str, Any])
async def create_node(request: NodeRequest):
    """
    创建节点
    在图数据库中创建新节点
    
    Args:
        request: 节点请求参数，包含标签和属性
        
    Returns:
        创建的节点信息
        
    Raises:
        HTTPException: 当API调用失败时抛出
    """
    try:
        # 获取Neo4j服务实例
        neo4j_service = ServiceFactory.get_neo4j_service()
        
        # 创建节点
        result = neo4j_service.create_node(
            label=request.label,
            properties=request.properties
        )
        
        return result
    except Exception as e:
        # 捕获并抛出异常
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/relationship")
async def create_relationship(request: RelationshipRequest):
    """
    创建关系
    在图数据库中创建节点间的关系
    
    Args:
        request: 关系请求参数，包含起始节点、结束节点、关系类型和属性
        
    Returns:
        创建的关系信息
        
    Raises:
        HTTPException: 当API调用失败时抛出
    """
    try:
        # 获取Neo4j服务实例
        neo4j_service = ServiceFactory.get_neo4j_service()
        
        # 创建关系
        result = neo4j_service.create_relationship(
            start_id=request.start_id,
            end_id=request.end_id,
            relationship_type=request.relationship_type,
            properties=request.properties
        )
        
        return result
    except Exception as e:
        # 捕获并抛出异常
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/query", response_model=List[Dict[str, Any]])
async def execute_query(request: QueryRequest):
    """
    执行Cypher查询
    在图数据库中执行自定义的Cypher查询
    
    Args:
        request: 查询请求参数，包含Cypher语句和参数
        
    Returns:
        查询结果列表
        
    Raises:
        HTTPException: 当API调用失败时抛出
    """
    try:
        # 获取Neo4j服务实例
        neo4j_service = ServiceFactory.get_neo4j_service()
        
        # 执行查询
        result = neo4j_service.execute_query(
            query=request.query,
            parameters=request.parameters
        )
        
        return result
    except Exception as e:
        # 捕获并抛出异常
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/related/{node_id}")
async def get_related_nodes(node_id: int, relationship_type: str = None):
    """
    获取相关节点
    查询与指定节点相关的其他节点
    
    Args:
        node_id: 节点ID
        relationship_type: 关系类型（可选）
        
    Returns:
        相关节点列表
        
    Raises:
        HTTPException: 当API调用失败时抛出
    """
    try:
        # 获取Neo4j服务实例
        neo4j_service = ServiceFactory.get_neo4j_service()
        
        # 获取相关节点
        result = neo4j_service.get_related_nodes(
            node_id=node_id,
            relationship_type=relationship_type
        )
        
        return result
    except Exception as e:
        # 捕获并抛出异常
        raise HTTPException(status_code=500, detail=str(e))