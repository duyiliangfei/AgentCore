from agent.model import Model
from agent.printer import ModelPrinterListener
from agent.prompt import render_prompt
from agent.session import Session
import os

session = Session()
model = Model()
listener = ModelPrinterListener(model)
session.add_message({"role": "system", "content": render_prompt("system")})

def read_file(filepath: str) -> str:
    """读取文件内容并以字符串形式返回"""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


# 测试：读取当前课件文件的前 200 个字符
content = read_file("./agent/prompt/system.j2")
print(content[:200])

def write_file(filepath: str, content: str) -> None:
    """将内容写入文件"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


# 测试：写入测试文件
write_file("test_write.txt", "Hello, this is a test file.\n这是测试文件。")
print(read_file("test_write.txt"))

session.tools = [
    # 工具1: 读文件
    {
        # 固定: function
        "type": "function",
        "function": {
            # 工具名称，会影响模型输出结果，通常为函数名
            "name": "read_file",
            # 自然语言描述函数功能，模型能理解 
            "description": "读取文件",
            # 参数的schema描述”
            "parameters": {
                "type": "object", # 固定为 object
                "properties": {
                    # 描述参数 filepath
                    "filepath":{
                        "type": "string",
                        "description": "文件的绝对路径，或相对于cwd的路径",
                    }
                },
                # 必填参数
                "required": ["filepath"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "写入文件",
            "parameters": {
                "type": "object", 
                "properties": {
                    "filepath":{
                        "type": "string",
                        "description": "文件的绝对路径，或相对于cwd的路径",
                    },
                    "content": {
                        "type": "string",
                        "description": "要写入的内容，该内容会完全覆盖文件原本内容"
                    }
                },
                "required": ["filepath", "content"]
            }
        }
    }
]

listener.listening = False # 暂时不监听流式输出

session.add_message({"role": "user", "content": "请在当前目录新建一个`uv.md`文件，写入UV的安装教程。直接新建就好"})
resp = model.invoke(session)
print(resp.print_raw())
session.save()

msg = session.messages[-1]
import json

tool_calls = msg["tool_calls"][0]
tool_id = tool_calls["id"]
tool_name = tool_calls["function"]["name"]
arguments = json.loads(tool_calls["function"]["arguments"])

print("tool id", tool_id)
print("tool name", tool_name)
print("arguments", arguments)
func = globals().get(tool_name)
if callable(func):
    func(**arguments)