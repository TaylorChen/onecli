#!/bin/bash

# --- OneCLI Setup Script ---
set -e

# 颜色定义
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}>>> 正在初始化 OneCLI 开发环境...${NC}"

# 1. 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到 python3，请先安装 Python 3.9+"
    exit 1
fi

# 2. 创建并激活虚拟环境
if [ ! -d "venv" ]; then
    echo -e ">>> 创建虚拟环境 (venv)..."
    python3 -m venv venv
fi

echo -e ">>> 安装/更新依赖项..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# 3. 赋予执行权限
chmod +x cli.sh

echo -e "${GREEN}==========================================${NC}"
echo -e "${GREEN} OneCLI 环境配置完成！${NC}"
echo -e " 使用命令: ${BLUE}./cli.sh [站点] [指令]${NC} 运行"
echo -e " 示例:"
echo -e "   ./cli.sh bili hot"
echo -e "   ./cli.sh zhihu hot"
echo -e "   ./cli.sh github top"
echo -e "${GREEN}==========================================${NC}"
