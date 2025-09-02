from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

load_dotenv()

def main():
    print("Hello from langchain-course!")

    information = """
    Rajesh Khanna born Jatin Khanna; 29 December 1942 – 18 July 2012) was an Indian actor, film producer and politician who worked in Hindi films. Regarded as one of the greatest and most successful actors in the history of Indian cinema, he is considered the first Superstar of Hindi cinema.[4][5] His accolades include five Filmfare Awards, and in 2013, he was posthumously awarded the Padma Bhushan, India's third highest civilian honour.

    Khanna made his acting debut in 1966 with Aakhri Khat, which was India's first official Academy Awards entry in 1967.[6] In 2005, he was honoured with the Filmfare Lifetime Achievement Award on the 50th anniversary of the Filmfare Awards.[7][8] He was a Member of Parliament in the 10th Lok Sabha from New Delhi Lok Sabha constituency between 1992 and 1996, elected in the 1992 New Delhi by-election as an Indian National Congress candidate.[9]

    He married Dimple Kapadia in March 1973, eight months before her debut film Bobby was released and had two daughters from the marriage. Their older daughter Twinkle Khanna is a former actress, who is married to actor Akshay Kumar, while their younger daughter Rinke Khanna is also a former actress.[10]

    Khanna died on 18 July 2012, after a period of illness
    """

    summary_template = """
    Given the information {information} about a person, I want you to create:
    1. A short summary
    2. Two interesting facts about the person
    """

    summary_prompt_template = PromptTemplate(
        template=summary_template,
        input_variables=["information"]
    )

    # llm  = ChatOpenAI(model="gpt-5", temperature=0)
    llm  = ChatOllama(model="gemma3:270m", temperature=0)

    chain = summary_prompt_template | llm

    response = chain.invoke({"information": information})
    print(response.content)

if __name__ == "__main__":
    main()
