# from langchain_core.messages import HumanMessage
# from langchain_openai import ChatOpenAI
# from langchain.tools import tool
# from langgraph.prebuilt import create_react_agent
# from dotenv import load_dotenv

# load_dotenv()

# def main():
#     model = ChatOpenAI(temperature=0)

#     tools = []
#     agent_executor = create_react_agent(model, tools)

#     print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
#     print("You can ask me to perform calculations or chat with me.")

#     while True:
#         user_input = input("\nyou: ").strip()

#         if user_input == "quit":
#             break

#         print("\nAssistant: ", end="")
#         for chunk in agent_executor.stream(
#             {"messages": [HumanMessage(content=user_input)]}
#         ):
#             if "agent" in chunk and "message" in chunk["agent"]:
#                 for message in chunk["agent"]["message"]:
#                     print(message.content, end="")

#         print()

# if __name__ == "__main__":
#     main()



from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()


def main():
    model = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite"
    )

    tools = []

    agent_executor = create_agent(model, tools)

    print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
    print("You can ask me questions.")

    while True:
        user_input = input("\nyou: ").strip()

        if user_input.lower() == "quit":
            break

        if not user_input:
            continue

        print("\nAssistant: ", end="")

        for message, metadata in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]},
            stream_mode="messages"
        ):
            if metadata.get("langgraph_node") == "model":
                    print(message.text, end="", flush=True)

        print()


if __name__ == "__main__":
    main()
