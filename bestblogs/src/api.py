import feedparser
from typing import List, Dict, Any, Optional
from bs4 import BeautifulSoup
import re

class BestBlogsAPI:
    def __init__(self):
        self.base_rss_url = "https://www.bestblogs.dev/feeds/rss"
        self.newsletter_rss_url = "https://www.bestblogs.dev/feeds/rss/newsletter"

    def _parse_html_full(self, html_content: str) -> Dict[str, Any]:
        """从 RSS 的 HTML 描述中提取深度信息"""
        if not html_content:
            return {}
        
        soup = BeautifulSoup(html_content, "html.parser")
        result = {
            "one_sentence": "",
            "detail_summary": "",
            "key_points": [],
            "score": "N/A",
            "tags": []
        }

        # 1. 提取 AI 评分
        score_match = re.search(r"AI 评分：</span>[^>]*>(\d+)<", html_content)
        if score_match:
            result["score"] = score_match.group(1)

        # 2. 提取摘要和观点
        for h3 in soup.find_all("h3"):
            text = h3.get_text()
            if "一句话摘要" in text:
                p = h3.find_next_sibling("p")
                if p: result["one_sentence"] = p.get_text(strip=True)
            elif "详细摘要" in text:
                p = h3.find_next_sibling("p")
                if p: result["detail_summary"] = p.get_text(strip=True)
            elif "主要观点" in text:
                ol = h3.find_next_sibling("ol")
                if ol:
                    result["key_points"] = [li.get_text(strip=True) for li in ol.find_all("li")]

        # 3. 提取标签
        tags_container = soup.find("span", string=re.compile("标签："))
        if tags_container:
            tags_span = tags_container.find_next_sibling("span")
            if tags_span:
                result["tags"] = [t.strip() for t in tags_span.get_text().split(",")]

        # 兜底：如果没解析到详细，取全文
        if not result["detail_summary"]:
            result["detail_summary"] = soup.get_text(separator=" ", strip=True)[:500] + "..."

        return result

    def get_articles(self, limit: int = 10) -> List[Dict[str, Any]]:
        return self._fetch_and_parse(f"{self.base_rss_url}?type=article&limit={limit}")

    def get_tweets(self, limit: int = 10) -> List[Dict[str, Any]]:
        return self._fetch_and_parse(f"{self.base_rss_url}?type=twitter&limit={limit}")

    def get_newsletters(self, limit: int = 10) -> List[Dict[str, Any]]:
        return self._fetch_and_parse(f"{self.newsletter_rss_url}?limit={limit}")

    def _fetch_and_parse(self, url: str) -> List[Dict[str, Any]]:
        feed = feedparser.parse(url)
        results = []
        for entry in feed.entries:
            description = entry.get("description", "")
            ai_info = self._parse_html_full(description)
            results.append({
                "title": entry.get("title", "No Title"),
                "link": entry.get("link", ""),
                "date": entry.get("published", ""),
                "author": entry.get("author", "BestBlogs"),
                **ai_info
            })
        return results
