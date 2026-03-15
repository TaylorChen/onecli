import typer
from .auth import V2exAuth
from .formatter import V2exFormatter
from typing import Optional
import json
from rich import print

app = typer.Typer()
auth = V2exAuth()
formatter = V2exFormatter()

@app.command()
def config(token: Optional[str] = None, cookies_json: Optional[str] = None):
    """配置 V2EX Token 或 Cookie (JSON 格式)"""
    if token:
        auth.save_config(token=token)
        print("[green]Token 已保存！[/green]")
    
    if cookies_json:
        try:
            cookies = json.loads(cookies_json)
            auth.save_config(cookies=cookies)
            print("[green]Cookies 已保存！[/green]")
        except json.JSONDecodeError:
            print("[red]错误: Cookies 必须是有效的 JSON 格式。[/red]")
    
    if not token and not cookies_json:
        current = auth.load_config()
        if current:
            if current.get("token"):
                print(f"当前 Token: {current.get('token')[:10]}...")
            if current.get("cookies"):
                print(f"当前已配置 Cookies 字段: {list(current.get('cookies').keys())}")
        else:
            print("未发现配置。")

@app.command()
def status():
    """检查当前登录状态 (Token 或 Cookie)"""
    config_data = auth.load_config()
    if not config_data:
        print("未发现任何配置，请先运行 config 命令。")
        return

    api = auth.get_api_client()
    
    # 1. 尝试检测 Cookie (模拟网页)
    if config_data.get("cookies"):
        print("正在检查 Cookie 状态...")
        web_status = api.get_login_status_v1()
        if web_status["success"]:
            print(f"[bold green]Cookie 登录成功![/bold green] 用户名: {web_status['username']}")
        else:
            print(f"[bold red]Cookie 检查失败:[/bold red] {web_status['message']}")

    # 2. 尝试检测 Token (API V2)
    if config_data.get("token"):
        print("\n正在检查 Token 状态...")
        api_profile = api.get_member_profile()
        if api_profile.get("success"):
            user = api_profile["result"]
            print(f"[bold green]Token 验证成功![/bold green] 用户名: {user['username']}")
            print(f"金币: {user.get('gold', 0)} 银币: {user.get('silver', 0)} 铜币: {user.get('bronze', 0)}")
        else:
            msg = api_profile.get("message", "Token 无效或已过期")
            print(f"[bold red]Token 验证失败:[/bold red] {msg}")

@app.command()
def hot():
    """查看最热主题"""
    api = auth.get_api_client()
    topics = api.get_hot_topics()
    formatter.print_topics(topics, title="V2EX 最热主题")

@app.command()
def latest():
    """查看最新主题"""
    api = auth.get_api_client()
    topics = api.get_latest_topics()
    formatter.print_topics(topics, title="V2EX 最新主题")

@app.command()
def view(topic_id: int):
    """查看主题详情及回复"""
    api = auth.get_api_client()
    topic = api.get_topic_detail(topic_id)
    if not topic:
        print(f"找不到主题 ID: {topic_id}")
        return
    replies = api.get_replies(topic_id)
    formatter.print_topic_detail(topic, replies)

@app.command()
def open_url(topic_id: int):
    """在浏览器中打开 V2EX 帖子"""
    import webbrowser
    url = f"https://www.v2ex.com/t/{topic_id}"
    print(f"正在打开: {url}")
    webbrowser.open(url)

@app.command()
def reply(topic_id: int, content: str):
    """回复主题 (需配置有效的 Cookie)"""
    api = auth.get_api_client()
    result = api.reply_topic(topic_id, content)
    if result["success"]:
        print(f"[bold green]成功:[/bold green] {result['message']}")
    else:
        print(f"[bold red]失败:[/bold red] {result['message']}")

@app.command()
def post(node: str, title: str, content: str):
    """发表新主题 (需配置有效的 Cookie)"""
    api = auth.get_api_client()
    result = api.post_topic(node, title, content)
    if result["success"]:
        print(f"[bold green]成功:[/bold green] {result['message']}")
    else:
        print(f"[bold red]失败:[/bold red] {result['message']}")

if __name__ == "__main__":
    app()
