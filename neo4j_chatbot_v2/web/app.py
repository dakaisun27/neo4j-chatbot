"""
Web 服务器 (web_app.py)
========================
提供 Web 界面访问 Neo4j 对话机器人。

功能：
- AI 对话
- /记录 命令存入知识图谱
- 写个文件 命令创建文件
- 图谱内容查看

运行方式：
    python web_app.py

访问地址：
    http://localhost:5000
"""

import sys
import io
import os
from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from openai import OpenAI
from config.settings import API_KEY, BASE_URL, CHAT_MODEL
from core.ai import EntityExtractor
from core.database import Neo4jStore

app = Flask(__name__)
CORS(app)

# 全局对象
client = OpenAI(base_url=BASE_URL, api_key=API_KEY)
extractor = EntityExtractor()
store = Neo4jStore()

# 会话存储（简单实现，生产环境应使用 Redis 等）
sessions = {}


@app.route('/')
def index():
    """主页"""
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """处理对话请求"""
    data = request.json
    user_input = data.get('message', '').strip()
    session_id = data.get('session_id', 'default')

    if not user_input:
        return jsonify({'error': '消息不能为空'}), 400

    # 获取或创建会话
    if session_id not in sessions:
        sessions[session_id] = [
            {"role": "system", "content": "你是一个乐于助人的AI助手，请用简洁、友好的语言回答用户的问题。"}
        ]

    messages = sessions[session_id]
    messages.append({"role": "user", "content": user_input})

    try:
        # 调用 AI
        response = client.chat.completions.create(
            model=CHAT_MODEL,
            messages=messages
        )
        ai_reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": ai_reply})

        return jsonify({
            'reply': ai_reply,
            'session_id': session_id
        })

    except Exception as e:
        return jsonify({'error': f'AI 调用失败: {str(e)}'}), 500


@app.route('/api/record', methods=['POST'])
def record():
    """记录到知识图谱"""
    data = request.json
    content = data.get('content', '').strip()

    if not content:
        return jsonify({'error': '内容不能为空'}), 400

    try:
        # 提取实体关系
        entities, relations = extractor.extract(content)

        if entities or relations:
            store.save(entities, relations, content)
            return jsonify({
                'success': True,
                'entity_count': len(entities),
                'relation_count': len(relations),
                'entities': entities,
                'relations': relations
            })
        else:
            return jsonify({
                'success': False,
                'message': '未能提取到实体或关系'
            })

    except Exception as e:
        return jsonify({'error': f'记录失败: {str(e)}'}), 500


@app.route('/api/extract', methods=['GET'])
def extract():
    """提取图谱记录"""
    limit = request.args.get('limit', 50, type=int)

    try:
        entities = store.get_all_entities(limit=limit)
        relations = store.get_all_relations(limit=limit)

        # 按类型分组实体
        entity_by_type = {}
        for e in entities:
            etype = e['type']
            if etype not in entity_by_type:
                entity_by_type[etype] = []
            entity_by_type[etype].append(e['name'])

        return jsonify({
            'entity_count': len(entities),
            'relation_count': len(relations),
            'entities': entities,
            'relations': relations,
            'entity_by_type': entity_by_type
        })

    except Exception as e:
        return jsonify({'error': f'提取失败: {str(e)}'}), 500


@app.route('/api/stats', methods=['GET'])
def stats():
    """获取统计信息"""
    try:
        stats_data = store.get_stats()
        return jsonify(stats_data)
    except Exception as e:
        return jsonify({'error': f'获取统计失败: {str(e)}'}), 500


@app.route('/api/clear', methods=['POST'])
def clear():
    """清空会话"""
    data = request.json
    session_id = data.get('session_id', 'default')

    if session_id in sessions:
        sessions[session_id] = [
            {"role": "system", "content": "你是一个乐于助人的AI助手，请用简洁、友好的语言回答用户的问题。"}
        ]

    return jsonify({'success': True})


@app.route('/api/create_file', methods=['POST'])
def create_file():
    """创建文件"""
    data = request.json
    filename = data.get('filename', '').strip()

    if not filename:
        return jsonify({'error': '文件名不能为空'}), 400

    try:
        # 创建空文件
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('')

        # 获取绝对路径
        abs_path = os.path.abspath(filename)

        return jsonify({
            'success': True,
            'filename': filename,
            'path': abs_path
        })

    except Exception as e:
        return jsonify({'error': f'创建文件失败: {str(e)}'}), 500


def cleanup():
    """清理资源"""
    store.close()


if __name__ == '__main__':
    import atexit
    atexit.register(cleanup)

    print("\n" + "=" * 60)
    print("Neo4j 对话机器人 Web 服务")
    print("=" * 60)
    print("\n访问地址: http://localhost:5000")
    print("按 Ctrl+C 停止服务\n")

    app.run(host='0.0.0.0', port=5000, debug=True)
