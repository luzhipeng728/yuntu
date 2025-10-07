#!/bin/bash

# 盛世云图渲染客户端 - 启动脚本

# 进入项目目录
cd "$(dirname "$0")"

echo "🚀 启动盛世云图渲染客户端..."
echo ""

# 使用uv运行应用
uv run python run_app.py

# 如果失败，提示用户
if [ $? -ne 0 ]; then
    echo ""
    echo "❌ 启动失败！"
    echo ""
    echo "请确保已安装以下依赖:"
    echo "  1. Python 3.10+"
    echo "  2. uv (pip install uv)"
    echo ""
    echo "然后运行: uv sync"
    echo ""
fi
