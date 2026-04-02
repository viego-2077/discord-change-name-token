import requests
import time
import threading
from concurrent.futures import ThreadPoolExecutor
from colorama import Fore, Style, init

init(autoreset=True)

class DiscordFast:
    def __init__(self):
        self.success = 0
        self.failed = 0
        self.lock = threading.Lock()
        self.threads = 10  

    def update_stats(self, status):
        with self.lock:
            if status: self.success += 1
            else: self.failed += 1

    def rename_worker(self, token, guild_id, new_nick):
        url = f"https://discord.com/api/v9/guilds/{guild_id}/members/@me"
        headers = {
            "Authorization": token.strip(),
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
            "X-Super-Properties": "eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiQ2hyb21lIiwiZGV2aWNlIjoiIiwic3lzdGVtX2xvY2FsZSI6InZpIn0="
        }
        payload = {"nick": new_nick}

        try:
            res = requests.patch(url, headers=headers, json=payload, timeout=10)
            if res.status_code in [200, 204]:
                print(f"{Fore.GREEN}[SUCCESS]{Style.RESET_ALL} {token[:15]}...")
                self.update_stats(True)
            elif res.status_code == 429:
                retry = res.json().get('retry_after', 5)
                time.sleep(retry)
                return self.rename_worker(token, guild_id, new_nick)
            else:
                print(f"{Fore.RED}[FAILED]{Style.RESET_ALL} {token[:15]}... | Code: {res.status_code}")
                self.update_stats(False)
        except:
            self.update_stats(False)

    def run(self):
        print(f"{Fore.MAGENTA}{'='*40}\n   DISCORD RENAME 2077       \n{'='*40}")
        
        file_path = input("[-] File token: ")
        guild_id = input("[-] Server ID: ")
        new_nick = input("[-] Nickname moi: ")

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                tokens = [line.strip() for line in f if line.strip()]
        except Exception as e:
            return print(f"Loi file: {e}")

        print(f"\n{Fore.CYAN}[!] Dang xu ly...\n")
        
        start_time = time.time()
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            for t in tokens:
                executor.submit(self.rename_worker, t, guild_id, new_nick)
                time.sleep(0.05)

        end_time = time.time()
        print(f"\n{Fore.MAGENTA}{'='*40}")
        print(f"{Fore.GREEN}Xong: {self.success} | {Fore.RED}Loi: {self.failed}")
        print(f"{Fore.YELLOW}Thoi gian: {round(end_time - start_time, 2)}s")
        print(f"{Fore.MAGENTA}{'='*40}")

if __name__ == "__main__":
    DiscordFast().run()