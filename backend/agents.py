from typing import TypedDict, Annotated, Sequence
import operator
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

# Define the State of the Agent Team
from backend.database import get_qdrant_client

# Define the State of the Agent Team
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    next_agent: str
    current_task: str
    approval_status: str # "PENDING", "APPROVED", "REJECTED"

# Mock Agents for now (until we have LLM connection)
def supervisor_node(state: AgentState):
    """The Chief of Staff: Decides who works next."""
    last_message = state["messages"][-1]
    print(f"Supervisor received: {last_message.content}")
    
    # Simple logic: If request contains "plan", send to Strategist
    if "plan" in last_message.content.lower():
        return {"next_agent": "Strategist", "messages": [AIMessage(content="Delegating to Strategist based on your request.")]}
    return {"next_agent": "END", "messages": [AIMessage(content="I'm not sure who to send this to.")]}

def strategist_node(state: AgentState):
    """The Strategist: Creates business plans."""
    print("Strategist is thinking...")
    
    # Query Qdrant for relevant knowledge
    try:
        client = get_qdrant_client()
        # Mock query vector - in real app we'd embed the user's request
        # results = client.search(collection_name="course_knowledge", query_vector=[0.1]*1536, limit=1)
        results = [] # Placeholder until we have embeddings 
        
        if results:
             knowledge = results[0].payload['text']
             plan = f"Based on knowledge: {knowledge}, here is the plan..."
        else:
             plan = "I checked Qdrant but found no specific knowledge yet. Here is a default plan: Launch a funnel based on Module 1 principles."
             
    except Exception as e:
        plan = f"I tried to consult the Brain (Qdrant) but failed: {e}. Defaulting to manual plan."

    return {"messages": [AIMessage(content=plan)], "next_agent": "CEO_Approval"}

# This will be constructed into a Graph later
