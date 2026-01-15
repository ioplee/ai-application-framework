"""
Qwen大模型服务
提供本地部署的Qwen2.5大模型接口
"""
from langchain.llms.base import LLM
from typing import Optional, List, Dict, Any
import requests
from config.settings import settings


class QwenLLM(LLM):
    """
    Qwen大模型封装类
    继承自LangChain的LLM基类，实现本地Qwen模型的调用
    """
    
    # 模型参数
    model_url: str = settings.LLM_API_URL
    
    @property
    def _llm_type(self) -> str:
        """
        大模型类型标识
        用于LangChain内部识别
        
        Returns:
            str: 模型类型
        """
        return "qwen"
    
    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        """
        调用大模型生成响应
        实现LLM基类的抽象方法
        
        Args:
            prompt: 输入提示文本
            stop: 停止词列表，模型遇到这些词会停止生成
            
        Returns:
            str: 模型生成的响应
        """
        # 构建请求参数
        data = {
            "prompt": prompt,
            "max_new_tokens": 512,
            "temperature": 0.7
        }
        
        # 添加停止词参数
        if stop:
            data["stop"] = stop
        
        # 发送请求到本地模型API
        response = requests.post(
            self.model_url,
            json=data,
            timeout=30
        )
        
        # 处理响应
        response.raise_for_status()  # 检查请求是否成功
        result = response.json()
        
        # 返回生成的文本
        return result.get("response", "")
    
    @property
    def _identifying_params(self) -> Dict[str, Any]:
        """
        识别参数
        用于LangChain日志和跟踪
        
        Returns:
            Dict[str, Any]: 模型识别参数
        """
        return {"model_url": self.model_url}


def get_llm() -> LLM:
    """
    获取大模型实例
    创建并返回QwenLLM实例
    
    Returns:
        LLM: Qwen大模型实例
    """
    return QwenLLM()