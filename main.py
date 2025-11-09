from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(a: float, b: float) -> str:
    """This is useful for performing basic arithmetic operations with numbers."""
    return f"The result of adding {a} and {b} is {a + b}."


@tool
def say_hello(name: str) -> str:
    """This tool greets the person with the provided name."""
    return f"Hello, {name}! I hope you are having a great day!"


def main():
    model = ChatOpenAI(temperature=0)

    tools = [calculator, say_hello]

    agent_executor = create_react_agent(model=model, tools=tools)

    print("Welcome to the AI Chat Agent. Type 'exit' to quit.")
    print("You can ask me anything!")

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break

        print("\n AI: ", end="")

        for chunk in agent_executor.stream({
            "messages": [HumanMessage(content=user_input)]
        }):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for msg  in chunk["agent"]["messages"]:
                    print(msg.content, end="")

        print()

if __name__ == "__main__":
    main()


