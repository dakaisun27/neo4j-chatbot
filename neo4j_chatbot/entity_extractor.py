"""
实体关系提取模块 (entity_extractor.py)
======================================
使用 LLM 从对话文本中提取结构化的实体和关系。

提取流程
--------
1. 将对话文本填充到提示词模板中
2. 调用 LLM API 获取 JSON 格式的提取结果
3. 解析并验证 JSON 结构
4. 返回实体列表和关系列表

错误处理
--------
- LLM 返回非 JSON 格式时，尝试从 Markdown 代码块中提取
- JSON 解析失败时，返回空列表并记录警告
- 网络或 API 错误时，返回空列表并记录错误
"""

from __future__ import annotations

import json
import re
from typing import List, Dict, Tuple

from openai import OpenAI

from config import (
    API_KEY,
    BASE_URL,
    EXTRACT_MODEL,
    EXTRACT_TEMPERATURE,
    EXTRACT_PROMPT_TEMPLATE,
)


class EntityExtractor:
    """
    实体关系提取器。

    使用 LLM 从自然语言文本中提取结构化的实体和关系。

    Examples
    --------
    >>> extractor = EntityExtractor()
    >>> entities, relations = extractor.extract("张三在北京工作")
    >>> print(entities)
    [{"name": "张三", "type": "人物"}, {"name": "北京", "type": "地点"}]
    >>> print(relations)
    [{"source": "张三", "target": "北京", "relation": "工作于"}]
    """

    def __init__(self) -> None:
        """初始化 OpenAI 客户端（兼容豆包 API）。"""
        self._client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

    def extract(self, text: str) -> Tuple[List[Dict], List[Dict]]:
        """
        从文本中提取实体和关系。

        Parameters
        ----------
        text : str
            待提取的对话文本。

        Returns
        -------
        entities : list of dict
            实体列表，每个元素格式为 ``{"name": str, "type": str}``。
        relations : list of dict
            关系列表，每个元素格式为 ``{"source": str, "target": str, "relation": str}``。

        Notes
        -----
        - 提取失败时返回两个空列表 ``([], [])``。
        - 错误信息会打印到标准输出，便于调试。
        """
        try:
            # 1. 构造提示词
            prompt = EXTRACT_PROMPT_TEMPLATE.format(text=text)

            # 2. 调用 LLM API
            response = self._client.chat.completions.create(
                model=EXTRACT_MODEL,
                messages=[
                    {"role": "system", "content": "你是知识图谱提取专家，只返回 JSON 格式结果。"},
                    {"role": "user", "content": prompt},
                ],
                temperature=EXTRACT_TEMPERATURE,
            )

            # 3. 提取响应文本
            result_text = response.choices[0].message.content.strip()

            # 4. 解析 JSON（处理 Markdown 代码块包裹的情况）
            json_text = self._extract_json_from_markdown(result_text)
            data = json.loads(json_text)

            # 5. 验证并返回
            entities = data.get("entities", [])
            relations = data.get("relations", [])

            return entities, relations

        except json.JSONDecodeError as e:
            print(f"[提取失败] JSON 解析错误: {e}")
            print(f"[原始响应] {result_text[:200]}...")
            return [], []

        except Exception as e:
            print(f"[提取失败] {type(e).__name__}: {e}")
            return [], []

    @staticmethod
    def _extract_json_from_markdown(text: str) -> str:
        """
        从 Markdown 代码块中提取 JSON 文本。

        Parameters
        ----------
        text : str
            可能包含 Markdown 代码块的文本。

        Returns
        -------
        str
            提取出的 JSON 文本，若无代码块则返回原文。

        Examples
        --------
        >>> EntityExtractor._extract_json_from_markdown('```json\\n{"a": 1}\\n```')
        '{"a": 1}'
        >>> EntityExtractor._extract_json_from_markdown('{"a": 1}')
        '{"a": 1}'
        """
        # 匹配 ```json ... ``` 或 ``` ... ```
        match = re.search(r"```(?:json)?\s*\n(.*?)\n```", text, re.DOTALL)
        if match:
            return match.group(1).strip()
        return text.strip()
