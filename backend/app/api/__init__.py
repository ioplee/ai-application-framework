"""
API路由配置
注册所有API端点路由
"""
from fastapi import APIRouter
from app.api.endpoints import chat, vector, graph

# 创建API路由器
router = APIRouter()

# 注册各个端点路由
router.include_router(chat.router, prefix="/chat", tags=["chat"])  # 聊天相关接口
router.include_router(vector.router, prefix="/vector", tags=["vector"])  # 向量存储相关接口
router.include_router(graph.router, prefix="/graph", tags=["graph"])  # 图数据库相关接口