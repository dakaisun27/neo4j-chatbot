#!/bin/bash
# 模块化版本测试脚本

echo "=========================================="
echo "Neo4j 对话机器人 v2.0 - 模块化版本测试"
echo "=========================================="
echo ""

# 进入项目目录
cd "$(dirname "$0")"

echo "1. 测试终端版本..."
echo "-------------------------------------------"

# 测试基本对话
python -X utf8 run_cli.py <<EOF
hello
exit
EOF

echo ""
echo "2. 测试文件创建..."
echo "-------------------------------------------"

# 创建测试文件
cat > test_input.txt <<'TESTEOF'
写个文件 test_v2.txt
exit
TESTEOF

python -X utf8 run_cli.py < test_input.txt

# 验证文件是否创建
if [ -f "test_v2.txt" ]; then
    echo "✅ 文件创建成功: test_v2.txt"
    ls -lh test_v2.txt
    rm test_v2.txt
else
    echo "❌ 文件创建失败"
fi

rm test_input.txt

echo ""
echo "3. 测试完成！"
echo "=========================================="
echo ""
echo "启动命令："
echo "  终端版本: python -X utf8 run_cli.py"
echo "  Web 版本: python run_web.py"
echo ""
