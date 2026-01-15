"""
聊天API端点
处理与大模型聊天相关的接口
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.service_factory import ServiceFactory

# 创建路由器
router = APIRouter()


class ChatRequest(BaseModel):
    """
    聊天请求模型
    定义聊天接口的请求参数
    """
    message: str  # 用户消息
    history: list = []  # 聊天历史


class ChatResponse(BaseModel):
    """
    聊天响应模型
    定义聊天接口的响应格式
    """
    response: str  # 助手响应
    history: list  # 更新后的聊天历史


@router.post("/completions", response_model=ChatResponse)
async def chat_completions(request: ChatRequest):
    """
    聊天完成接口
    接收用户消息，调用大模型生成响应
    
    Args:
        request: 聊天请求参数，包含用户消息和历史记录
        
    Returns:
        聊天响应，包含助手回复和更新后的历史记录
        
    Raises:
        HTTPException: 当API调用失败时抛出
    """
    try:
        # 获取大模型实例
        llm = ServiceFactory.get_llm()
        
        # 构建完整的对话历史
        full_prompt = "\n".join([
            f"{'User' if i % 2 == 0 else 'Assistant'}: {msg}"
            for i, msg in enumerate(sum(request.history, []))
        ]) + f"\nUser: {request.message}\nAssistant:"
        
        # 调用大模型生成响应
        response = llm(full_prompt)
        
        # 更新历史记录
        new_history = request.history + [[request.message, response]]
        
        # 返回响应
        return ChatResponse(
            response=response,
            history=new_history
        )
    except Exception as e:
        # 捕获并抛出异常
        raise HTTPException(status_code=500, detail=str(e))