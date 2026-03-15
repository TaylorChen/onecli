import httpx
from bs4 import BeautifulSoup
from typing import List, Dict, Any

class GitHubTrendingAPI:
    def __init__(self):
        self.client = httpx.Client(
            base_url="https://github.com",
            headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            },
            follow_redirects=True
        )

    def get_trending(self, language: str = None, spoken_language: str = None, since: str = "daily") -> List[Dict[str, Any]]:
        """从 GitHub Trending 页面解析热门项目列表"""
        url = "/trending"
        if language:
            url += f"/{language}"
        
        params = {"since": since}
        if spoken_language:
            params["spoken_language_code"] = spoken_language
        
        resp = self.client.get(url, params=params)
        soup = BeautifulSoup(resp.text, "html.parser")
        
        repos = []
        repo_rows = soup.select("article.Box-row")
        
        for row in repo_rows:
            # 1. 提取全名 (Author/Repo)
            h2 = row.select_one("h2.h3 a")
            full_name = h2.get_text(strip=True).replace(" ", "")
            url_path = h2["href"]
            
            # 2. 提取描述
            desc_el = row.select_one("p.col-9")
            description = desc_el.get_text(strip=True) if desc_el else "No description"
            
            # 3. 提取语言、Star 和 Fork
            lang_el = row.select_one("[itemprop='programmingLanguage']")
            language_name = lang_el.get_text(strip=True) if lang_el else "Unknown"
            
            stats = row.select("a.Link--muted.d-inline-block.mr-3")
            stars = stats[0].get_text(strip=True) if len(stats) > 0 else "0"
            forks = stats[1].get_text(strip=True) if len(stats) > 1 else "0"
            
            # 4. 提取今日新增 Star (Added stars)
            added_stars_el = row.select_one("span.d-inline-block.float-sm-right")
            added_stars = added_stars_el.get_text(strip=True) if added_stars_el else "0"
            
            repos.append({
                "full_name": full_name,
                "url": f"https://github.com{url_path}",
                "description": description,
                "language": language_name,
                "stars": stars,
                "forks": forks,
                "added_stars": added_stars
            })
            
        return repos
