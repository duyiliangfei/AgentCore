from agent.config import any_search_settings
import requests
import json

class Client:
    def __init__(self):
        self.base_url = any_search_settings.base_url
        self.headers = {
            "Authorization": any_search_settings.api_key,
            "Content-Type": "application/json"
        }

    def search(self, query: str):
        """调用 AnySearch 查询接口，失败时返回 None。"""
        if not self.base_url:
            raise ValueError("ANYSEARCH_BASE_URL 未配置")
        payload = {
            "query": query
        }
        try:
            resp = requests.post(f"{self.base_url}/v1/search", headers=self.headers, json=payload, timeout=15)
            resp.raise_for_status()
            result = resp.json()
            return json.dumps(result, ensure_ascii=False)
        except (requests.RequestException, ValueError) as e:
            print(e)
            return None

    def extract(self, url: str):
        """调用 AnySearch 网页提取接口，失败时返回 None。"""
        try:
           response = requests.post(
                f"{self.base_url}/v1/extract", 
                headers={
                    "Authorization": self.headers["Authorization"]
                },
                json={"url": url}
               )
           return response.json()
        except Exception as e:
            print(e)
            return None

client = Client()