# Simple AI Agent using Google ADK style workflow

class SimpleAgent:
    def __init__(self, name):
        self.name = name

    def think(self, user_input):
        if "hello" in user_input.lower():
            return "Hello! How can I help you?"
        
        elif "weather" in user_input.lower():
            return self.get_weather()
        
        else:
            return "I am processing your request..."

    def get_weather(self):
        # Example tool function
        return "Today's weather is sunny."

# Create agent
agent = SimpleAgent("ADK-Agent")

# User interaction
while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Agent: Goodbye!")
        break

    response = agent.think(user)
    print("Agent:", response)