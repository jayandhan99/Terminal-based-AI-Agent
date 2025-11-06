# main.py
from agent import ConversationAgent

def main():
    print("\n🧠  LangChain Tools Agent (Terminal Version)")
    print("Type 'exit' or 'quit' to stop.\n")

    agent = ConversationAgent()

    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in {"exit", "quit"}:
                print("👋 Goodbye!")
                break

            response = agent.run(user_input)
            print(f"Agent: {response}\n")

        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    main()
