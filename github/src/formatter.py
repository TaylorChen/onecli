from rich.console import Console
from rich.table import Table
from typing import List, Dict, Any

console = Console()

class GitHubFormatter:
    @staticmethod
    def print_trending(repos: List[Dict[str, Any]], title: str = "GitHub Trending Repositories"):
        table = Table(title=title)
        table.add_column("Rank", justify="right", style="cyan", no_wrap=True)
        table.add_column("Repository", style="green")
        table.add_column("Lang", style="yellow")
        table.add_column("Stars", justify="right", style="magenta")
        table.add_column("Today", justify="right", style="bold yellow")
        table.add_column("Description", style="dim")

        for idx, repo in enumerate(repos, 1):
            table.add_row(
                str(idx),
                repo["full_name"],
                repo["language"],
                repo["stars"],
                repo["added_stars"],
                repo["description"][:60] + ("..." if len(repo["description"]) > 60 else "")
            )
        
        console.print(table)
