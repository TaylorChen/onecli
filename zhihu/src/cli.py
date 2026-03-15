import typer
import webbrowser
from .auth import ZhihuAuth
from .formatter import ZhihuFormatter
from typing import Optional
import json
from rich import print

app = typer.Typer()
auth = ZhihuAuth()
formatter = ZhihuFormatter()

@app.command()
def config(cookies_json: Optional[str] = None):
    """配置知乎 Cookie (JSON 格式)"""
    if cookies_json:
        try:
            cookies = json.loads(cookies_json)
            auth.save_config(cookies=cookies)
            print("[green]Cookies 已保存！[/green]")
        except json.JSONDecodeError:
            print("[red]错误: Cookies 必须是有效的 JSON 格式。[/red]")
    else:
        current = auth.load_config()
        if current and current.get("cookies"):
            print(f"当前已配置 Cookies 字段: {list(current.get('cookies').keys())}")
        else:
            print("未发现配置。请通过浏览器 F12 获取 Cookie 并以 JSON 格式导入。")

@app.command()
def status():
    """检查当前登录状态"""
    api = auth.get_api_client()
    user = api.get_me()
    
    if "id" in user:
        print(f"[bold green]登录成功![/bold green]")
        print(f"用户名: {user.get('name')}")
        print(f"勋章数: {len(user.get('badge', []))}")
        print(f"简介: {user.get('headline', 'N/A')}")
    else:
        print("[bold red]未登录或 Cookie 已失效。[/bold red]")
        if "error" in user:
            print(f"错误信息: {user['error']}")

@app.command()
def hot():
    """查看知乎热榜"""
    api = auth.get_api_client()
    items = api.get_hot_list()
    formatter.print_hot_list(items)

@app.command()
def feed(next: Optional[str] = None):
    """查看“关注”动态 (需登录，支持分页)"""
    api = auth.get_api_client()
    data = api.get_feed(url=next)
    if data and data.get("data"):
        # 保存最近一次获取的 Feed 流数据，方便 open 命令快速访问
        auth.save_last_feed(data)
        formatter.print_feed(data)
    else:
        print("[yellow]无法获取 Feed 流，请先通过 config 命令配置有效的 Cookie。[/yellow]")

@app.command()
def open(id_or_index: str):
    """通过序号或 ID 在浏览器中打开内容 (序号需先运行 feed)"""
    # 尝试作为序号处理
    if id_or_index.isdigit():
        idx = int(id_or_index)
        last_feed = auth.load_last_feed()
        if last_feed and "data" in last_feed:
            items = last_feed.get("data", [])
            if 1 <= idx <= len(items):
                target = items[idx-1].get("target", {})
                url = formatter.get_target_url(target)
                print(f"正在打开序号 [bold cyan]{idx}[/bold cyan]: {url}")
                webbrowser.open(url)
                return
            elif not (id_or_index.startswith("1") and len(id_or_index) > 5):
                # 如果数字没那么长，且不在范围内，可能是 index 越界
                print(f"[red]错误: 序号 {idx} 超出范围 (1-{len(items)})。请重新运行 feed 命令获取最新列表。[/red]")
                return

    # 作为普通 ID 处理
    url = f"https://www.zhihu.com/question/{id_or_index}" if id_or_index.isdigit() else f"https://www.zhihu.com/search?q={id_or_index}"
    print(f"正在打开 ID: {url}")
    webbrowser.open(url)

@app.command()
def open_url(id: str):
    """[已废弃，请使用 open] 在浏览器中打开问题 (通过 ID)"""
    open(id)

if __name__ == "__main__":
    app()
