import httpx
from typing import List, Dict, Any

class HnAPI:
    def __init__(self):
        self.client = httpx.Client(
            base_url="https://hacker-news.firebaseio.com/v0",
            headers={"User-Agent": "cli-any/1.0.0"}
        )

    def get_top_stories(self, count: int = 15) -> List[Dict[str, Any]]:
        """获取前 N 条热门故事的详细信息"""
        # 1. 获取 ID 列表
        ids_resp = self.client.get("/topstories.json")
        ids = ids_resp.json()[:count]
        
        # 2. 批量获取每个 Item 的详情 (简单起见，这里同步请求)
        stories = []
        for story_id in ids:
            item_resp = self.client.get(f"/item/{story_id}.json")
            stories.append(item_resp.json())
        return stories

    def get_item_detail(self, item_id: int) -> Dict[str, Any]:
        """获取单个条目的详情（包括评论 ID）"""
        resp = self.client.get(f"/item/{item_id}.json")
        return resp.json()
