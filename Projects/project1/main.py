from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

@tool
def calculator(a: float, b:float) -> str:
    """Useful for performing basic arithmetic operations with numbers""" #for the docstring of the calculator tool
    return f"The result of adding {a} and {b} is: {a + b}"

def main():
    model = ChatOpenAI(model="gpt-4.1-mini", temperature=0)

    tools = [calculator]
    agent_executor = create_agent(model=model, tools=tools)

    print("Welcome to the React Agent! Type 'exit' to quit.")
    print("You can ask questions or give commands to the agent.")

    while True:
        user_input = input("\nYou: ").strip() # For user input and separation of the input from the prompt

        if user_input == "exit":
            print("Exiting the React Agent. Goodbye!")
            break

        print("\nAssistant: ", end="") # for not skipping the line and printing the assistant's response on the same line
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]} # Stream the agent's response
        ):
            if "model" in chunk and "messages" in chunk["model"]: #using model instead of agent and checking if the model and messages keys are present in the chunk
                for message in chunk["model"]["messages"]: #for each message in the agent's response
                    print(message.content, end="") 

if __name__ == "__main__": #for running the main function when the script is executed directly
    main()                
        
