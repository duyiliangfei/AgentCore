from agent.agent import Agent
from agent.printer import ModelPrinterListener

listener = ModelPrinterListener()
agent = Agent(model_listener=listener)

agent.invoke("帮我查一查苹果最新发布了哪些产品？")
agent.session.print_friendly()