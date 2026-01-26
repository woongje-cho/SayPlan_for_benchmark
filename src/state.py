from typing import TypedDict, Annotated, List, Dict, Any, Union
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class SayPlanState(TypedDict):
    
    # Core Data
    goal: str
    scene_name: str
    scene_graph: Dict[str, Any]
    collapsed_graph: Dict[str, Any]
    memory: List[str]
    messages: Annotated[List[BaseMessage], add_messages]
    
    # Search/Planning Metadata
    search_attempts: int
    failed_attempts: int
    plan_attempts: int
    plan: str
    error: Union[str, None]
    feedback: Union[str, None]

class SayPlanInput(TypedDict):
    """Input schema for the SayPlan agent."""
    goal: str
    scene_name: str

