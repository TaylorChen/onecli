import httpx
import json
from typing import Optional, Dict, Any

class BiliAPI:
    def __init__(self, cookies: Optional[Dict[str, str]] = None):
        self.client = httpx.Client(
            headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Referer": "https://t.bilibili.com/",
                "Origin": "https://t.bilibili.com",
                "Accept": "application/json, text/plain, */*"
            },
            cookies=cookies,
            follow_redirects=True
        )

    def get_qrcode(self) -> Dict[str, Any]:
        """获取二维码登录信息"""
        resp = self.client.get("https://passport.bilibili.com/x/passport-login/web/qrcode/generate")
        return resp.json()["data"]

    def poll_qrcode(self, qrcode_key: str) -> httpx.Response:
        """轮询二维码扫描状态"""
        return self.client.get(
            "https://passport.bilibili.com/x/passport-login/web/qrcode/poll",
            params={"qrcode_key": qrcode_key}
        )

    def get_hot_videos(self, page: int = 1, size: int = 20) -> Dict[str, Any]:
        """获取热门视频列表"""
        resp = self.client.get("https://api.bilibili.com/x/web-interface/popular", params={"pn": page, "ps": size})
        return resp.json()["data"]

    def search_videos(self, keyword: str, page: int = 1) -> Dict[str, Any]:
        """搜索视频"""
        resp = self.client.get(
            "https://api.bilibili.com/x/web-interface/search/all/v2",
            params={"keyword": keyword, "page": page}
        )
        return resp.json()["data"]

    def get_video_detail(self, bvid: str) -> Dict[str, Any]:
        """获取视频详情"""
        resp = self.client.get("https://api.bilibili.com/x/web-interface/view", params={"bvid": bvid})
        return resp.json()["data"]

    def get_followed_dynamics(self, offset: str = "", page: int = 1) -> Dict[str, Any]:
        """获取关注者的动态列表"""
        url = "https://api.bilibili.com/x/polymer/web-dynamic/v1/feed/all"
        params = {
            "timezone_offset": -480,
            "type": "all",
            "page": page,
            "offset": offset
        }
        resp = self.client.get(url, params=params)
        return resp.json()["data"]

    def get_dynamic_detail(self, id_str: str) -> Dict[str, Any]:
        """获取单条动态的详情"""
        url = "https://api.bilibili.com/x/polymer/web-dynamic/v1/detail"
        resp = self.client.get(url, params={"id": id_str})
        res_json = resp.json()
        if res_json.get("code") != 0:
            return {"error": res_json.get("message", "Unknown Error"), "code": res_json.get("code")}
        return res_json["data"]["item"]

    def post_dynamic(self, content: str, csrf: str) -> Dict[str, Any]:
        """发布纯文字动态 (切换至最稳定的 api.vc 经典接口)"""
        url = "https://api.vc.bilibili.com/dynamic_svr/v1/dynamic_svr/create"
        
        # 经典接口参数：
        # dynamic_id: 0 (发布新动态固定为 0)
        # type: 4 (纯文字动态)
        # rid: 0
        # content: 文字内容
        # extension: 扩展信息
        # csrf_token / csrf: 校验 Token
        payload = {
            "dynamic_id": 0,
            "type": 4,
            "rid": 0,
            "content": content,
            "extension": '{"emoji_type":1}',
            "at_uids": "",
            "ctrl": "[]",
            "csrf_token": csrf,
            "csrf": csrf
        }
        
        headers = {
            "Content-Type": "application/x-www-form-urlencoded",
            "Referer": "https://t.bilibili.com/",
            "Origin": "https://t.bilibili.com"
        }
        
        resp = self.client.post(url, data=payload, headers=headers)
        
        try:
            return resp.json()
        except json.JSONDecodeError:
            return {
                "code": -999,
                "message": f"API 响应解析失败 (HTTP {resp.status_code})",
                "url_attempted": url,
                "response_body_full": resp.text
            }
