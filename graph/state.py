
from typing import TypedDict, Annotated
from langgraph.graph import add_messages
from langchain_core.messages import BaseMessage


class AgentState(TypedDict):

    # Project information
    project_name: str
    project_description: str
    user_requirements: list[str]
    tech_stack: list[str]
    project_constraints: list[str]

    # Planning
    research_results: str
    architecture_design: str
    development_plan: list[dict]

    # Code
    code_files: dict[str, str]
    modified_files: list[str]
    current_code_version: int

    # Human-in-the-loop
    approval_required: bool
    approval_status: str
    pending_approval: str
    user_feedback: str
    rejection_reason: str

    # Testing
    test_results: str
    test_status: str
    failed_tests: list[str]
    error_logs: list[str]

    # Code review
    review_feedback: str
    review_status: str
    issues_found: list[str]

    # Workflow
    messages: Annotated[list[BaseMessage], add_messages]
    current_agent: str
    completed_tasks: list[str]
    workflow_status: str
    iteration_count: int

