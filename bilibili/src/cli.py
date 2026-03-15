import typer
from .auth import BiliAuth
from .formatter import BiliFormatter
from typing import Optional
import json

app = typer.Typer()
auth = BiliAuth()
formatter = BiliFormatter()

@app.command()
def login():
    """通过二维码登录 Bilibili"""
    auth.login_qr()

@app.command()
def hot(page: int = 1):
    """查看热门视频"""
    api = auth.get_api_client()
    data = api.get_hot_videos(page=page)
    formatter.print_hot_videos(data["list"])

@app.command()
def feed(page: int = 1):
    """查看关注者的动态"""
    api = auth.get_api_client()
    data = api.get_followed_dynamics(page=page)
    formatter.print_dynamics(data["items"])

@app.command()
def dynamic(id: str):
    """查看单条动态的完整内容 (使用纯数字 ID)"""
    if id.lower().startswith("bv"):
        print(f"提示: '{id}' 看起来是一个视频 ID (BVID)。")
        print(f"请使用: ./cli.sh bili view {id}")
        return
    
    api = auth.get_api_client()
    item = api.get_dynamic_detail(id)
    if "error" in item:
        print(f"错误: {item['error']} (Code: {item['code']})")
        return
    formatter.print_dynamic_detail(item)

@app.command()
def open_url(id: str):
    """在浏览器中打开视频或动态的网页"""
    import webbrowser
    url = ""
    if id.lower().startswith("bv"):
        url = f"https://www.bilibili.com/video/{id}"
    else:
        url = f"https://t.bilibili.com/{id}"
    
    print(f"正在打开: {url}")
    webbrowser.open(url)

@app.command()
def search(keyword: str):
    """搜索视频"""
    api = auth.get_api_client()
    data = api.search_videos(keyword=keyword)
    results = data.get("result", [])
    for res in results:
        if res.get("result_type") == "video":
            formatter.print_search_results(res["data"])
            break

@app.command()
def view(bvid: str):
    """查看视频详情"""
    api = auth.get_api_client()
    data = api.get_video_detail(bvid=bvid)
    formatter.print_video_detail(data)

@app.command()
def post(content: str):
    """发布文字动态 (需登录)"""
    csrf = auth.get_csrf()
    if not csrf:
        print("错误: 未登录或未找到 CSRF Token，请先使用 login 命令并确认手机已确认。")
        return
    api = auth.get_api_client()
    resp = api.post_dynamic(content, csrf)
    if resp.get("code") == 0:
        print("发布成功！")
    else:
        print(f"发布失败: {resp.get('message')}")
        # 输出完整调试信息
        if "url_attempted" in resp:
            print(f"尝试的 URL: {resp['url_attempted']}")
        if "response_body_full" in resp:
            print(f"完整响应内容: \n{resp['response_body_full']}")

if __name__ == "__main__":
    app()
