from langchain_community.chat_models import ChatOllama

from langchain.agents import AgentExecutor, create_react_agent
from langchain import hub
from core.tools import create_service_tool, record_service_interaction_tool, recommend_services_tool 
 
def create_agent_executor(): 
    llm = ChatOllama(model="gemma3")
    tools = [create_service_tool, record_service_interaction_tool,recommend_services_tool]
    prompt = hub.pull("hwchase17/react") 
    agent = create_react_agent(llm, tools, prompt) 
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        max_iterations=5
    )

    return agent_executor
 
AI_AGENT_EXECUTOR = create_agent_executor()
