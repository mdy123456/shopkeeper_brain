# util/llm_utils.py

import logging
from typing import Optional

from langchain_openai import ChatOpenAI

from config.lm_config import lm_config

logger = logging.getLogger(__name__)


def get_llm(model: Optional[str] = None, temperature: Optional[float] = None) -> ChatOpenAI:
    """
    创建兼容 OpenAI 协议的大模型客户端

    :param model: 模型名称，默认使用配置中的文本模型
    :param temperature: 采样温度，默认使用配置中的温度值
    :return: ChatOpenAI 实例
    """
    return ChatOpenAI(
        model=model or lm_config.llm_model,
        api_key=lm_config.api_key,
        base_url=lm_config.base_url,
        temperature=lm_config.llm_temperature if temperature is None else temperature,
    )


def get_vl_llm(temperature: Optional[float] = None) -> ChatOpenAI:
    """创建多模态（视觉）大模型客户端"""
    return get_llm(model=lm_config.vl_model, temperature=temperature)


if __name__ == "__main__":
    # 创建大模型客户端 -> 发起一次对话 -> 打印返回内容
    print(f"base_url: {lm_config.base_url}")
    print(f"model: {lm_config.llm_model}")

    llm = get_llm()
    response = llm.invoke("请只回复两个字：可用")
    print(f"response: {response.content}")

    print("LLM 可用")
