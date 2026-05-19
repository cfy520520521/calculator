from agents import CodeAgent, SummaryAgent, ResearchAgent, QuoteAgent

class AgentManager:
    def __init__(self):
        self.agents = {}
    
    def initialize_agents(self):
        self.agents["code"] = CodeAgent()
        self.agents["summary"] = SummaryAgent()
        self.agents["research"] = ResearchAgent()
        self.agents["quote"] = QuoteAgent()
        
        for agent_name, agent in self.agents.items():
            if hasattr(agent, 'create_agent'):
                agent.create_agent()
            print(f"Agent '{agent.name}' initialized successfully")
    
    def get_agent(self, agent_type):
        if agent_type in self.agents:
            return self.agents[agent_type]
        else:
            raise ValueError(f"Unknown agent type: {agent_type}")
    
    def chat_with_agent(self, agent_type, message=None):
        agent = self.get_agent(agent_type)
        
        if hasattr(agent, 'agent') and agent.agent is None:
            agent.create_agent()
        
        if hasattr(agent, 'generate_reply'):
            return agent.generate_reply(message)
        elif hasattr(agent.agent, 'generate_reply'):
            return agent.agent.generate_reply(messages=[{"role": "user", "content": message}])
        return None
