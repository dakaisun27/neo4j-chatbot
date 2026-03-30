"""
AI 对话客户端
=============
封装 OpenAI 兼容的 API 调用。
"""

from openai import OpenAI
from config import API_KEY, BASE_URL, CHAT_MODEL


class ChatClient:
    """AI 对话客户端"""

    def __init__(self):
        """初始化客户端"""
        self.client = OpenAI(base_url=BASE_URL, api_key=API_KEY)
        self.model = CHAT_MODEL

    def chat(self, messages: list) -> str:
        """
        发送对话请求

        Args:
            messages: 对话历史

        Returns:
            AI 回复内容
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages
        )
        return response.choices[0].message.content
