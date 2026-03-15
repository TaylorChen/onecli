from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from typing import List, Dict, Any

console = Console()

class BestBlogsFormatter:
    @staticmethod
    def print_items(items: List[Dict[str, Any]], title: str = "BestBlogs Content"):
        table = Table(title=title, border_style="blue")
        table.add_column("Index", justify="right", style="cyan")
        table.add_column("Score", justify="center", style="magenta")
        table.add_column("Title", style="bold green", ratio=1)
        table.add_column("Summary", style="dim", ratio=2)

        for idx, item in enumerate(items, 1):
            table.add_row(
                str(idx),
                str(item.get("score", "N/A")),
                item["title"],
                item.get("one_sentence") or item.get("detail_summary")[:100] + "..."
            )
        
        console.print(table)

    @staticmethod
    def print_detail(item: Dict[str, Any]):
        # 构建主要观点文本
        points_text = ""
        if item.get("key_points"):
            points_text = "\n\n[bold yellow]💡 主要观点:[/bold yellow]\n" + \
                          "\n".join([f"• {p}" for p in item["key_points"]])

        # 构建标签
        tags_text = f"\n\n[dim]标签: {', '.join(item.get('tags', []))}[/dim]" if item.get("tags") else ""

        panel = Panel(
            f"[bold green]{item['title']}[/bold green]\n"
            f"[dim]作者: {item['author']} | 发布时间: {item['date']}[/dim]\n"
            f"[bold magenta]AI 评分: {item.get('score', 'N/A')}[/bold magenta]\n\n"
            f"[yellow]📝 详细摘要:[/yellow]\n{item['detail_summary']}"
            f"{points_text}"
            f"{tags_text}",
            title="BestBlogs AI 深度详情",
            expand=False,
            border_style="blue"
        )
        console.print(panel)
