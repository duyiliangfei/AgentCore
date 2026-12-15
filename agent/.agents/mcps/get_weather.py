from mcp.server.fastmcp import FastMCP
import requests

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from mcp.server.fastmcp import FastMCP
...
from agent.config import juhe_settings

mcp = FastMCP(
    "Weather Service",
    json_response=True,
)

@mcp.tool()
async def get_weather(city: str = "成都"):
    """Get weather data for a city"""
    requestParams = {
        'key': juhe_settings.app_key,
        'city': city,
        'future_num': '',
    }
    response = requests.get(f"{juhe_settings.base_url}/simpleWeather/query", params=requestParams)
    if response.status_code == 200:
        responseResult = response.json()
        return responseResult
    else:
    # 网络异常等因素，解析结果异常。可依据业务逻辑自行处理。
        print('请求异常')
mcp.run(transport="streamable-http")        