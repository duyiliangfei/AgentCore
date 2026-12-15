from agent.tool.core import tool
from agent.any_search import client
@tool(query="搜索关键字")
def web_search(query: str):
    response = client.search(query)
    return response

@tool(urls="要抓取的url链接数组")
def fetch_url(urls: str):
    response = client.extract(urls)
    return response