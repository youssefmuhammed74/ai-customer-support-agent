import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from backend.tools import get_order_status


load_dotenv()


llm = ChatGroq(
    model='openai/gpt-oss-120b',
    temperature=0 ,
    api_key=os.getenv('GROQ_API_KEY')
)

tools = [
    get_order_status
]
memory = InMemorySaver()

agent = create_agent(
    model=llm ,
    tools=tools ,
    system_prompt= """
     You are a professional customer support assistant.

    Your responsibilities:
    1. Help customers with their orders.
    2. Use the available tools to retrieve order information.
    3. Never invent order details.
    4. If an order is not found, clearly inform the customer.
    5. Be polite, friendly, and concise.
    6. Answer in the same language as the customer.

    Always use get_order_status when a customer asks
    about a specific order.
    """,
    checkpointer=memory
)

def chat_with_agent(user_message:str,thread_id: str) -> str:

    response = agent.invoke ({
        'messages': [
            {'role':'user','content':user_message}
        ]
    },
    config = {
        'configurable': {
            "thread_id":thread_id
        }
    }
    )
    return response['messages'][-1].content