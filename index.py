from agent.model import Model
from agent.printer import ModelPrinterListener
from agent.prompt import render_prompt
from agent.session import Session
import json
import os

session = Session()
model = Model()
listener = ModelPrinterListener(model)
session.add_message({"role": "system", "content": render_prompt("system")})

from pydantic import BaseModel, Field

from agent.tool.core.tool import Tool

def write_file(filepath: str, content: str) -> None:
    """将内容写入文件"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

tool = Tool(write_file, param_descriptions={
    "filepath": "文件的绝对路径或相对于cwd的路径",
    "content": "待写入的文件内容"
})

# tool(filepath="uv.md", content="123123123")
print(tool.schema())