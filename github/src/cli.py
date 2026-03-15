import typer
import webbrowser
from .api import GitHubTrendingAPI
from .formatter import GitHubFormatter
from typing import Optional

app = typer.Typer()
api = GitHubTrendingAPI()
formatter = GitHubFormatter()

@app.command()
def top(language: Optional[str] = None, since: str = "daily"):
    """查看今日趋势项目 (since: daily, weekly, monthly)"""
    repos = api.get_trending(language=language, since=since)
    formatter.print_trending(repos, title=f"GitHub Trending ({language or 'All'} | {since})")

@app.command()
def open_url(rank: int, language: Optional[str] = None, since: str = "daily"):
    """在浏览器中打开对应排名的项目"""
    repos = api.get_trending(language=language, since=since)
    if 0 < rank <= len(repos):
        url = repos[rank-1]["url"]
        print(f"正在打开: {url}")
        webbrowser.open(url)
    else:
        print(f"无效的排名: {rank}")

if __name__ == "__main__":
    app()
