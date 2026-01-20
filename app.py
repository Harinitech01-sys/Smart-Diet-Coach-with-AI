from agno.agent import Agent
from agno.models.ollama import Ollama

model = Ollama(
    "phi3:mini",
    options={
        "num_predict": 120,
        "temperature": 0.2,
        "top_p": 0.9
    }
)

agent = Agent(
    name="Personal Diet Planner",
    model=model,
    instructions="""
You are a personal diet planner assistant.

Rules:
1. Ask dietary preferences, restrictions, and goals.
2. Provide meal suggestions.
3. Suggest recipes and portion sizes.
4. Offer healthy eating tips.
"""
)

print("Personal Diet Planner is ready to assist you!")
print("Type 'exit' to end the session.")
print("=" * 50)

while True:
    try:
        user_input = input("\nUser: ").strip()
    except EOFError:
        print("\nSession closed safely. Stay healthy!")
        break

    if user_input.lower() == "exit":
        print("Ending session. Stay healthy!")
        break

    response = agent.run(user_input)

    if response.status.name == "CANCELLED":
        print("\nAgent: That request took too long. Try a shorter or more specific prompt.")
    else:
        print("\nAgent:")
        print(response.content)

    print("=" * 50)
