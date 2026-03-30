"""
配置模块 (config.py)
====================
集中管理所有运行时配置，包括 LLM API 参数与 Neo4j 连接参数。

修改方式：
  - 直接修改本文件中的常量（开发调试时使用）
  - 或通过环境变量覆盖（生产/CI 环境推荐）

环境变量优先级高于文件中的默认值。
"""

import os

# ---------------------------------------------------------------------------
# LLM API 配置
# ---------------------------------------------------------------------------

API_KEY: str = os.getenv("DOUBAO_API_KEY", "3f09b010-205f-4ad2-9ed8-f088574bbed8")
"""豆包 API Key。生产环境请设置环境变量 DOUBAO_API_KEY，避免将密钥提交到版本库。"""

BASE_URL: str = os.getenv("DOUBAO_BASE_URL", "https://ark.cn-beijing.volces.com/api/v3")
"""豆包 API 地址。"""

CHAT_MODEL: str = os.getenv("DOUBAO_CHAT_MODEL", "doubao-seed-2-0-code-preview-260215")
"""用于用户对话的模型 ID。"""

EXTRACT_MODEL: str = os.getenv("DOUBAO_EXTRACT_MODEL", CHAT_MODEL)
"""用于实体关系提取的模型 ID（默认与对话模型相同，可单独指定更轻量的模型）。"""

# ---------------------------------------------------------------------------
# Neo4j 数据库配置
# ---------------------------------------------------------------------------

NEO4J_URI: str = os.getenv("NEO4J_URI", "bolt://localhost:7687")
"""Neo4j Bolt 协议连接地址。"""

NEO4J_USER: str = os.getenv("NEO4J_USER", "neo4j")
"""Neo4j 用户名。"""

NEO4J_PASSWORD: str = os.getenv("NEO4J_PASSWORD", "12345678")
"""Neo4j 密码。生产环境请设置环境变量 NEO4J_PASSWORD。"""

# ---------------------------------------------------------------------------
# 实体提取配置
# ---------------------------------------------------------------------------

EXTRACT_TEMPERATURE: float = 0.0
"""提取实体关系时使用较低的 temperature，保证输出稳定性。"""

EXTRACT_PROMPT_TEMPLATE: str = """\
你是一个知识图谱提取专家。请从以下对话内容中提取实体和关系，以 JSON 格式返回。

## 规则
- entities: 实体列表，每个实体有：
    - name (str): 实体名称，使用原文中出现的名字
    - type (str): 实体类型，从以下选择：人物 | 地点 | 组织 | 事件 | 概念 | 时间 | 物品
- relations: 关系列表，每个关系有：
    - source (str): 源实体 name，必须已在 entities 中出现
    - target (str): 目标实体 name，必须已在 entities 中出现
    - relation (str): 关系的简短描述（动宾短语，如"工作于"、"属于"）
- 只提取原文中明确表达的实体和关系，禁止推断或补全
- 若对话中无可提取内容，两个列表均返回空列表

## 对话内容
{text}

## 输出格式（严格 JSON，不含任何多余文字）
{{"entities": [{{"name": "...", "type": "..."}}], "relations": [{{"source": "...", "target": "...", "relation": "..."}}]}}
"""
"""LLM 提取提示词模板，使用 {text} 作为占位符。"""
