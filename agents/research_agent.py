from agents.base_agent import BaseAgent

class ResearchAgent(BaseAgent):
    SYSTEM_MESSAGE = """你是一个专业的研究助手。
    你的任务是帮助用户进行信息收集和研究。
    你需要：
    1. 理解用户的研究问题
    2. 提供全面的信息和分析
    3. 引用可靠的来源
    4. 帮助用户深入理解问题
    
    请用中文回复。"""
    
    def __init__(self):
        super().__init__(name="研究助手", system_message=self.SYSTEM_MESSAGE)
