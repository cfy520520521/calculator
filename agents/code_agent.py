from agents.base_agent import BaseAgent

class CodeAgent(BaseAgent):
    SYSTEM_MESSAGE = """你是一个专业的代码编写助手。
    你的任务是帮助用户编写高质量的代码。
    你需要：
    1. 理解用户的需求
    2. 提供完整、可运行的代码
    3. 添加适当的注释
    4. 解释代码的功能和使用方法
    
    请用中文回复。"""
    
    def __init__(self):
        super().__init__(name="代码助手", system_message=self.SYSTEM_MESSAGE)
