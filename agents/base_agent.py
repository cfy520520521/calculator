import autogen
from config import Config

class BaseAgent:
    def __init__(self, name, system_message):
        self.name = name
        self.system_message = system_message
        self.agent = None
    
    def create_agent(self):
        config_list = [
            {
                "model": Config.MODEL_NAME,
                "api_key": Config.OPENAI_API_KEY,
                "base_url": Config.OPENAI_API_BASE,
                "temperature": Config.TEMPERATURE,
            }
        ]
        
        self.agent = autogen.AssistantAgent(
            name=self.name,
            system_message=self.system_message,
            llm_config={"config_list": config_list},
        )
        
        return self.agent
