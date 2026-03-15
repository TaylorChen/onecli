from rich.console import Console
from rich.table import Table
from typing import List, Dict, Any

console = Console()

class HnFormatter:
    @staticmethod
    def print_top_stories(stories: List[Dict[str, Any]]):
        table = Table(title="Hacker News Top Stories")
        table.add_column("Rank", justify="right", style="cyan", no_wrap=True)
        table.add_column("Title", style="green")
        table.add_column("Score", justify="right", style="magenta")
        table.add_column("Author", style="yellow")
        table.add_column("ID", style="dim")

        for idx, story in enumerate(stories, 1):
            if not story: continue
            table.add_row(
                str(idx),
                story.get("title", "No Title"),
                str(story.get("score", 0)),
                story.get("by", "N/A"),
                str(story.get("id", ""))
            )
        
        console.print(table)
