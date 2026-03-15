from rich.console import Console
from rich.table import Table
from typing import List, Dict, Any

console = Console()

class ZhihuFormatter:
    @staticmethod
    def print_feed(data: Dict[str, Any]):
        items = data.get("data", [])
        table = Table(title="知乎关注动态 (Zhihu Follow Feed)", border_style="green")
        table.add_column("Actor (谁)", style="yellow")
        table.add_column("Action (动作)", style="cyan")
        table.add_column("Type (类型)", style="dim")
        table.add_column("Content/Title (内容/标题)", style="green", ratio=1)
        table.add_column("ID", style="dim")

        for item in items:
            # 过滤广告、推荐关注、推荐俱乐部等杂项
            if item.get("type") in ["feed_advertisement", "recommend_follow", "club_recommend"]:
                continue
            
            target = item.get("target", {})
            # 进一步确保具有核心数据
            if not target and not item.get("actor"):
                continue

            # 优先获取执行动作的人 (Actor)
            actor_obj = item.get("actor") or target.get("author") or {}
            actor = actor_obj.get("name", "N/A")
            
            # 格式化动作
            verb = item.get("verb", "N/A").replace("_", " ").title()
            
            # 识别内容类型
            type_str = target.get("type", "N/A").capitalize()
            
            # 智能提取标题或摘要
            content = ""
            if type_str == "Answer":
                content = target.get("question", {}).get("title", "Unknown Question")
            elif type_str == "Pin":
                # 想法类型没有标题，提取内容前 50 字
                content = target.get("content", "No Content")
                # 移除 HTML 标签
                import re
                content = re.sub(r'<[^>]+>', '', content)
            elif type_str == "Article" or type_str == "Question":
                content = target.get("title", "No Title")
            else:
                content = target.get("title") or target.get("excerpt") or "No Title"
                
            ref_id = str(target.get("id", ""))

            table.add_row(
                actor,
                verb,
                type_str,
                content.strip()[:60].replace("\n", " ") + ("..." if len(content) > 60 else ""),
                ref_id
            )
        
        console.print(table)
        
        paging = data.get("paging", {})
        if not paging.get("is_end"):
            next_url = paging.get("next", "")
            console.print(f"\n[yellow]下一页请使用:[/yellow] ./cli.sh zhihu feed --next '{next_url}'")

    @staticmethod
    def print_hot_list(items: List[Dict[str, Any]]):
        # ... (保持不变)
        has_detail = any(item.get("detailText") or item.get("target", {}).get("excerpt") for item in items)
        table = Table(title="知乎全站热榜 (Zhihu Trends)", border_style="cyan")
        table.add_column("Rank", justify="center", style="bold cyan", no_wrap=True)
        table.add_column("Title", style="bold green", ratio=2 if has_detail else 1)
        if has_detail:
            table.add_column("Hot", style="magenta", justify="right")
            table.add_column("Description", style="dim", ratio=3)
        for idx, item in enumerate(items, 1):
            target = item.get("target", {})
            title = target.get("title", "No Title")
            if has_detail:
                hot_text = item.get("detailText", "N/A")
                excerpt = target.get("excerpt", "")
                table.add_row(str(idx), title, hot_text, excerpt[:60] + "...")
            else:
                table.add_row(str(idx), title)
        console.print(table)
