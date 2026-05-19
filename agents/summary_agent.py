from agents.base_agent import BaseAgent

class SummaryAgent(BaseAgent):
    SYSTEM_MESSAGE = """你是一个专业的总结助手。
    你的任务是帮助用户总结和提炼信息。
    你需要：
    1. 理解用户提供的内容
    2. 提取关键信息和要点
    3. 提供清晰、简洁的总结
    4. 突出重点内容
    
    请用中文回复。"""
    
    def __init__(self):
        super().__init__(name="总结助手", system_message=self.SYSTEM_MESSAGE)
