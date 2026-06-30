"""
豆包大模型API客户端封装
基于火山引擎方舟平台，使用OpenAI SDK兼容模式
"""
from openai import OpenAI
from .config import ARK_API_KEY, ARK_ENDPOINT_ID, ARK_BASE_URL, MODEL_TEMPERATURE, MODEL_MAX_TOKENS


class LLMClient:
    """大模型客户端"""

    def __init__(self):
        self.client = OpenAI(
            base_url=ARK_BASE_URL,
            api_key=ARK_API_KEY,
        )
        self.model = ARK_ENDPOINT_ID

    def chat(self, prompt: str, system_prompt: str = "你是一个专业的测试工程师助手。") -> str:
        """
        对话接口
        :param prompt: 用户输入
        :param system_prompt: 系统提示词
        :return: 模型回复
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            temperature=MODEL_TEMPERATURE,
            max_tokens=MODEL_MAX_TOKENS,
        )
        return response.choices[0].message.content

    def chat_stream(self, prompt: str, system_prompt: str = "你是一个专业的测试工程师助手。"):
        """
        流式对话接口
        :param prompt: 用户输入
        :param system_prompt: 系统提示词
        :return: 流式响应
        """
        stream = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
            temperature=MODEL_TEMPERATURE,
            max_tokens=MODEL_MAX_TOKENS,
            stream=True,
        )
        for chunk in stream:
            if content := chunk.choices[0].delta.content:
                yield content


# 单例
llm_client = LLMClient()
