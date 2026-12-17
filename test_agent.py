

from backend.agent import chat_with_agent

# Same ID means same conversation
conversation_id = "test-conversation-1"

response1 = chat_with_agent(
    "Where is my order 1025?",
    conversation_id
)

print("AI:", response1)

print("----------------------")

response2 = chat_with_agent(
    "What is its status?",
    conversation_id
)

print("AI:", response2)

