from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from typing import Dict, List, Any

console = Console()

class BiliFormatter:
    @staticmethod
    def print_hot_videos(videos: List[Dict[str, Any]]):
        table = Table(title="Bilibili 热门视频")
        table.add_column("Index", justify="right", style="cyan", no_wrap=True)
        table.add_column("BVID", style="magenta")
        table.add_column("Title", style="green")
        table.add_column("Author", style="yellow")
        table.add_column("Play", justify="right")

        for idx, video in enumerate(videos, 1):
            table.add_row(
                str(idx),
                video["bvid"],
                video["title"][:40] + ("..." if len(video["title"]) > 40 else ""),
                video["owner"]["name"],
                str(video["stat"]["view"])
            )
        
        console.print(table)

    @staticmethod
    def print_video_detail(video: Dict[str, Any]):
        panel = Panel(
            f"[bold green]{video['title']}[/bold green]\n\n"
            f"[yellow]作者:[/yellow] {video['owner']['name']}\n"
            f"[yellow]简介:[/yellow] {video['desc']}\n\n"
            f"[cyan]播放:[/cyan] {video['stat']['view']}  "
            f"[cyan]弹幕:[/cyan] {video['stat']['danmaku']}  "
            f"[cyan]点赞:[/cyan] {video['stat']['like']}",
            title=f"视频详情: {video['bvid']}",
            expand=False
        )
        console.print(panel)

    @staticmethod
    def print_search_results(results: List[Dict[str, Any]]):
        table = Table(title="搜索结果")
        table.add_column("BVID", style="magenta")
        table.add_column("Title", style="green")
        table.add_column("Author", style="yellow")

        for item in results:
            if item.get("type") == "video":
                table.add_row(
                    item["bvid"],
                    item["title"].replace("<em class=\"keyword\">", "").replace("</em>", ""),
                    item["author"]
                )
        
        console.print(table)

    @staticmethod
    def print_dynamics(items: List[Dict[str, Any]]):
        table = Table(title="关注动态")
        table.add_column("Type", style="cyan")
        table.add_column("Author", style="yellow")
        table.add_column("Content/Title", style="green")
        table.add_column("ID/BVID", style="magenta")

        for item in items:
            try:
                modules = item.get("modules", {})
                author_module = modules.get("module_author", {})
                author = author_module.get("name", "Unknown")
                
                type_str = item.get("type", "UNKNOWN")
                content = ""
                ref_id = item.get("id_str", "")

                dyn_module = modules.get("module_dynamic", {})
                if not dyn_module:
                    table.add_row(type_str, author, "[dim]此动态内容暂时无法解析[/dim]", ref_id)
                    continue

                major = dyn_module.get("major")
                desc = dyn_module.get("desc")

                if major and major.get("archive"): # 视频动态
                    content = major["archive"].get("title", "No Title")
                    ref_id = major["archive"].get("bvid", ref_id)
                    type_str = "Video"
                elif major and major.get("draw"): # 图文动态
                    content = desc.get("text", "")[:40] if desc else "Image post"
                    type_str = "Draw"
                elif major and major.get("live_rcmd"): # 直播推荐
                    content = "正在直播"
                    type_str = "Live"
                else: # 纯文字或其他
                    content = desc.get("text", "")[:40] if desc else "Other Content"
                    type_str = type_str.replace("DYNAMIC_TYPE_", "")

                table.add_row(
                    type_str,
                    author,
                    content.replace("\n", " ") + ("..." if len(content) >= 40 else ""),
                    ref_id
                )
            except Exception:
                table.add_row("ERROR", "N/A", "[red]解析失败[/red]", "")
        
        console.print(table)

    @staticmethod
    def print_dynamic_detail(item: Dict[str, Any]):
        modules = item.get("modules", {})
        author = modules.get("module_author", {})
        dyn = modules.get("module_dynamic", {})
        stat = modules.get("module_stat", {})
        
        full_text = ""
        desc = dyn.get("desc")
        if desc:
            full_text = desc.get("text", "")
        
        major = dyn.get("major")
        extra_info = ""
        if major and major.get("archive"):
            v = major["archive"]
            extra_info = f"\n\n[bold cyan]关联视频:[/bold cyan]\n标题: {v['title']}\nBVID: {v['bvid']}\n简介: {v['desc'][:100]}..."

        panel = Panel(
            f"[bold yellow]{author.get('name', 'Unknown')}[/bold yellow] [dim]{author.get('pub_time', '')}[/dim]\n\n"
            f"{full_text}"
            f"{extra_info}\n\n"
            f"[cyan]点赞:[/cyan] {stat.get('like', {}).get('count', 0)}  "
            f"[cyan]转发:[/cyan] {stat.get('forward', {}).get('count', 0)}  "
            f"[cyan]评论:[/cyan] {stat.get('comment', {}).get('count', 0)}",
            title=f"动态详情: {item.get('id_str')}",
            expand=False
        )
        console.print(panel)
