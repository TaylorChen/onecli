import typer
import webbrowser
from .api import HnAPI
from .formatter import HnFormatter

app = typer.Typer()
api = HnAPI()
formatter = HnFormatter()

@app.command()
def top(count: int = 15):
    """查看最热故事"""
    stories = api.get_top_stories(count=count)
    formatter.print_top_stories(stories)

@app.command()
def open_url(id: int):
    """在浏览器中打开故事原文或评论页"""
    item = api.get_item_detail(id)
    url = item.get("url") or f"https://news.ycombinator.com/item?id={id}"
    print(f"正在打开: {url}")
    webbrowser.open(url)

if __name__ == "__main__":
    app()
