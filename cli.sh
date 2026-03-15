#!/bin/bash

# 获取当前脚本所在目录
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 检查 venv 是否存在
if [ ! -d "$DIR/venv" ]; then
    echo "错误: 未找到虚拟环境 (venv)。请先运行 ./setup.sh。"
    exit 1
fi

# 检查子命令
SUB=$1
case $SUB in
    bili)
        shift
        $DIR/venv/bin/python $DIR/bilibili/main.py "$@"
        ;;
    v2)
        shift
        $DIR/venv/bin/python $DIR/v2ex/main.py "$@"
        ;;
    hn)
        shift
        $DIR/venv/bin/python $DIR/hn/main.py "$@"
        ;;
    github)
        shift
        $DIR/venv/bin/python $DIR/github/main.py "$@"
        ;;
    zhihu)
        shift
        $DIR/venv/bin/python $DIR/zhihu/main.py "$@"
        ;;
    best)
        shift
        $DIR/venv/bin/python $DIR/bestblogs/main.py "$@"
        ;;
    *)
        echo "OneCLI - 万能多站点聚合命令行工具"
        echo ""
        echo "使用方法: ./cli.sh [bili|v2|hn|github|zhihu|best] [命令]"
        echo ""
        echo "示例:"
        echo "  ./cli.sh hn top"
        echo "  ./cli.sh github top --language python"
        echo "  ./cli.sh zhihu hot"
        echo "  ./cli.sh best tweets"
        exit 1
        ;;
esac
