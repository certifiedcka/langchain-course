from dotenv import load_dotenv

load_dotenv()

from langchain import hub
from langchain.agents import create_react_agent, AgentExecutor
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

tools = [TavilySearch()]
llm = ChatOpenAI(model="gpt-4", temperature=0)
react_prompt = hub.pull("hwchase17/react")
agent = create_react_agent(llm, tools, prompt=react_prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
chain = agent_executor



def main():
    result = chain.invoke(
        input={
            "input" : "Search for 3 job posting for a AWS devops engineer in India or remote or jobs allowed from India and list their results"
        }
    )
    print(result)



if __name__ == "__main__":
    main()
