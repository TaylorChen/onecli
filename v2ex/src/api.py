import httpx
from typing import Optional, Dict, Any, List
from bs4 import BeautifulSoup
import re

class V2exAPI:
    def __init__(self, token: Optional[str] = None, cookies: Optional[Dict[str, str]] = None):
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        if token:
            headers["Authorization"] = f"Bearer {token}"
        
        self.client = httpx.Client(
            base_url="https://www.v2ex.com",
            headers=headers,
            cookies=cookies,
            follow_redirects=True
        )

    def get_hot_topics(self) -> List[Dict[str, Any]]:
        """获取最热主题"""
        resp = self.client.get("/api/topics/hot.json")
        return resp.json()

    def get_latest_topics(self) -> List[Dict[str, Any]]:
        """获取最新主题"""
        resp = self.client.get("/api/topics/latest.json")
        return resp.json()

    def get_topic_detail(self, topic_id: int) -> Dict[str, Any]:
        """获取主题详情 (V1)"""
        resp = self.client.get("/api/topics/show.json", params={"id": topic_id})
        data = resp.json()
        return data[0] if data else {}

    def get_replies(self, topic_id: int) -> List[Dict[str, Any]]:
        """获取回复 (V1)"""
        resp = self.client.get("/api/replies/show.json", params={"topic_id": topic_id})
        return resp.json()

    def get_member_profile(self) -> Dict[str, Any]:
        """获取个人信息 (V2, 需 Token)"""
        url = "/api/v2/member/profile"
        resp = self.client.get(url)
        return resp.json()

    def get_login_status_v1(self) -> Dict[str, Any]:
        """检查 Cookie 登录状态 (通过解析网页)"""
        resp = self.client.get("/")
        soup = BeautifulSoup(resp.text, "html.parser")
        top_link = soup.find("a", {"href": re.compile(r"^/member/")})
        if top_link:
            return {"success": True, "username": top_link.get_text()}
        return {"success": False, "message": "未登录或 Cookie 已失效"}

    def _get_once_token(self, url: str) -> Optional[str]:
        """从页面中获取 once 令牌"""
        resp = self.client.get(url)
        soup = BeautifulSoup(resp.text, "html.parser")
        once_input = soup.find("input", {"name": "once"})
        return once_input["value"] if once_input else None

    def reply_topic(self, topic_id: int, content: str) -> Dict[str, Any]:
        """模拟网页回帖 (需有效的 Cookie)"""
        topic_url = f"/t/{topic_id}"
        once = self._get_once_token(topic_url)
        if not once:
            return {"success": False, "message": "无法获取 once 令牌，请检查 Cookie 是否有效。"}
        
        resp = self.client.post(
            f"/t/{topic_id}",
            data={"content": content, "once": once},
            headers={"Referer": f"https://www.v2ex.com/t/{topic_id}"}
        )
        
        if resp.status_code == 200:
            return {"success": True, "message": "回复成功！"}
        return {"success": False, "message": f"回复失败，状态码: {resp.status_code}"}

    def post_topic(self, node_name: str, title: str, content: str) -> Dict[str, Any]:
        """模拟网页发帖 (需有效的 Cookie)"""
        new_url = f"/new/{node_name}"
        once = self._get_once_token(new_url)
        if not once:
            return {"success": False, "message": "无法获取 once 令牌或节点权限受限。"}
        
        resp = self.client.post(
            "/new",
            data={
                "title": title,
                "content": content,
                "node_name": node_name,
                "once": once
            },
            headers={"Referer": f"https://www.v2ex.com/new/{node_name}"}
        )
        
        if resp.status_code == 200:
            return {"success": True, "message": "发帖成功！"}
        return {"success": False, "message": f"发帖失败，状态码: {resp.status_code}"}
