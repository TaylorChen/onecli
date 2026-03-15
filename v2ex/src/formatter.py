from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from typing import Dict, List, Any

console = Console()

class V2exFormatter:
    @staticmethod
    def print_topics(topics: List[Dict[str, Any]], title: str = "V2EX 主题"):
        table = Table(title=title)
        table.add_column("ID", justify="right", style="cyan", no_wrap=True)
        table.add_column("Title", style="green")
        table.add_column("Node", style="yellow")
        table.add_column("Author", style="magenta")
        table.add_column("Replies", justify="right")

        for topic in topics:
            table.add_row(
                str(topic["id"]),
                topic["title"][:50] + ("..." if len(topic["title"]) > 50 else ""),
                topic["node"]["title"],
                topic["member"]["username"],
                str(topic["replies"])
            )
        
        console.print(table)

    @staticmethod
    def print_topic_detail(topic: Dict[str, Any], replies: List[Dict[str, Any]]):
        panel = Panel(
            f"[bold green]{topic['title']}[/bold green]\n\n"
            f"[yellow]作者:[/yellow] {topic['member']['username']}  "
            f"[yellow]节点:[/yellow] {topic['node']['title']}  "
            f"[yellow]时间:[/yellow] {topic.get('created', 'N/A')}\n\n"
            f"{topic['content']}",
            title=f"主题: {topic['id']}",
            expand=False
        )
        console.print(panel)

        if replies:
            console.print("\n[bold]最新回复:[/bold]")
            for idx, reply in enumerate(replies[:10], 1): # 仅展示前10条
                console.print(f"[cyan]{idx}.[/cyan] [magenta]{reply['member']['username']}[/magenta]: {reply['content']}")
        else:
            console.print("\n[dim]暂无回复[/dim]")
