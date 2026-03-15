import httpx
import json
from typing import List, Dict, Any, Optional

class ZhihuAPI:
    def __init__(self, cookies: Optional[Dict[str, str]] = None):
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Referer": "https://www.zhihu.com/",
            "Accept": "application/json, text/plain, */*"
        }
        self.client = httpx.Client(
            headers=headers,
            cookies=cookies,
            follow_redirects=True,
            timeout=10.0
        )

    def get_me(self) -> Dict[str, Any]:
        """获取当前登录用户信息"""
        url = "https://www.zhihu.com/api/v4/me"
        try:
            resp = self.client.get(url)
            return resp.json()
        except Exception as e:
            return {"error": str(e)}

    def get_feed(self, url: Optional[str] = None) -> Dict[str, Any]:
        """获取“关注”动态 Feed 流 (需登录，支持分页)"""
        # 使用 v3 moments 接口，更稳定
        if not url:
            url = "https://www.zhihu.com/api/v3/moments?limit=8&desktop=true"
        
        try:
            resp = self.client.get(url)
            resp.raise_for_status() # 确保请求成功
            return resp.json()
        except Exception as e:
            print(f"获取 Feed 流失败: {e}")
            return {}

    def get_hot_list(self) -> List[Dict[str, Any]]:
        """获取知乎全站热榜或搜索趋势"""
        # 如果已经配置了 Cookie，尝试调用功能更全的 V3 热榜接口
        if self.client.cookies:
            url = "https://www.zhihu.com/api/v3/feed/topstory/hot-lists/total?limit=50"
            try:
                resp = self.client.get(url)
                if resp.status_code == 200:
                    return resp.json().get("data", [])
            except:
                pass
        
        # 兜底：使用公开的移动端搜索热词接口
        url = "https://www.zhihu.com/api/v4/search/top_search"
        try:
            resp = self.client.get(url)
            data = resp.json()
            words = data.get("top_search", {}).get("words", [])
            # 标准化数据结构以兼容之前的格式
            return [{"target": {"title": w["query"], "excerpt": w["display_query"], "type": "search"}} for w in words]
        except:
            return []
