import json
import os
import time
import httpx
from pathlib import Path
from typing import Dict, Optional
import qrcode
from rich.console import Console
from .api import BiliAPI

CONFIG_DIR = Path.home() / ".config" / "onecli" / "bilibili"
CONFIG_FILE = CONFIG_DIR / "config.json"
console = Console()

class BiliAuth:
    def __init__(self):
        self.config_dir = CONFIG_DIR
        self.config_file = CONFIG_FILE
        self._ensure_config_dir()
        self.api = BiliAPI()

    def _ensure_config_dir(self):
        self.config_dir.mkdir(parents=True, exist_ok=True)

    def save_config(self, data: Dict):
        with open(self.config_file, "w") as f:
            json.dump(data, f)

    def load_config(self) -> Optional[Dict]:
        if not self.config_file.exists():
            return None
        with open(self.config_file, "r") as f:
            try:
                return json.load(f)
            except:
                return None

    def get_api_client(self) -> BiliAPI:
        config = self.load_config()
        if config and "cookies" in config:
            return BiliAPI(cookies=config["cookies"])
        return BiliAPI()

    def get_csrf(self) -> Optional[str]:
        config = self.load_config()
        if config and "cookies" in config:
            # 兼容：bili_jct 是 CSRF Token 的核心字段
            return config["cookies"].get("bili_jct")
        return None

    def login_qr(self):
        """二维码登录流程"""
        data = self.api.get_qrcode()
        url = data["url"]
        qrcode_key = data["qrcode_key"]

        # 打印二维码到终端
        qr = qrcode.QRCode()
        qr.add_data(url)
        qr.make()
        qr.print_ascii(invert=True)

        console.print("[bold cyan]请扫描二维码并在手机上确认登录...[/bold cyan]")

        while True:
            # 轮询状态，使用改进后的完整响应接口
            resp_obj = self.api.poll_qrcode(qrcode_key)
            resp_data = resp_obj.json()["data"]
            code = resp_data["code"]
            
            if code == 0:
                # 登录成功
                console.print("[bold green]登录成功！[/bold green]")
                # 捕获响应中的所有 Cookie
                cookies = dict(resp_obj.cookies)
                self.save_config({"cookies": cookies})
                break
            elif code == 86101: # 未扫码
                pass
            elif code == 86038: # 已失效
                console.print("[bold red]二维码已失效，请重试。[/bold red]")
                break
            elif code == 86090: # 已扫码未确认
                console.print("[yellow]已扫码，请在手机上确认...[/yellow]")
            
            time.sleep(2)
