from google.adk.agents import Agent
from tools import add_task, list_tasks,list_notes,add_note,plan_day



task_agent = Agent(
    name="task_manager",
    model="gemini-2.5-flash",
    instruction=
    """You are a task management assistant.
     When user says:
     add task, use add_task tool
     show tasks or list_tasks use list_tasks tool
     add notes use add_note tool
     list notes use list_notes tool
     plan my day use plan_day tool
     """,
     tools=[add_task, list_tasks,add_note,list_notes,plan_day]
    )

root_agent = Agent(
    model='gemini-2.5-flash',
    name='personal_assistant',
    description='A helpful assistant for managing tasks',
    instruction='A helpful assistant that manages tasks',
    sub_agents=[task_agent],
)