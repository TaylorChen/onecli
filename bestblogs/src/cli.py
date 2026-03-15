import typer
import webbrowser
from .api import BestBlogsAPI
from .formatter import BestBlogsFormatter
from typing import Optional

app = typer.Typer()
api = BestBlogsAPI()
formatter = BestBlogsFormatter()

@app.command()
def tweets(limit: int = 15):
    """查看最新热门推文"""
    items = api.get_tweets(limit=limit)
    formatter.print_items(items, title="BestBlogs - Latest Tweets")

@app.command()
def articles(limit: int = 15):
    """查看最新精选文章"""
    items = api.get_articles(limit=limit)
    formatter.print_items(items, title="BestBlogs - Featured Articles")

@app.command()
def newsletters(limit: int = 10):
    """查看往期周报列表"""
    items = api.get_newsletters(limit=limit)
    formatter.print_items(items, title="BestBlogs - Newsletters")

@app.command()
def view(type: str, index: int = typer.Argument(1)):
    """查看内容的详细 AI 摘要和主要观点 (type: tweets, articles, newsletters)"""
    items = []
    if type == "tweets":
        items = api.get_tweets(limit=max(20, index))
    elif type == "articles":
        items = api.get_articles(limit=max(20, index))
    elif type == "newsletters":
        items = api.get_newsletters(limit=max(20, index))
    
    if 0 < index <= len(items):
        formatter.print_detail(items[index-1])
    else:
        print(f"无效的索引: {index}")

@app.command()
def open_url(type: str, index: int = typer.Argument(1)):
    """在浏览器中打开内容原文 (type: tweets, articles, newsletters)"""
    items = []
    if type == "tweets":
        items = api.get_tweets(limit=max(20, index))
    elif type == "articles":
        items = api.get_articles(limit=max(20, index))
    elif type == "newsletters":
        items = api.get_newsletters(limit=max(20, index))
    
    if 0 < index <= len(items):
        url = items[index-1]["link"]
        print(f"正在打开: {url}")
        webbrowser.open(url)
    else:
        print(f"无效的索引: {index}")

if __name__ == "__main__":
    app()
