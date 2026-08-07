from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_agent

import os
from dotenv import load_dotenv

from tools.rag_tools import retrieve_university_documents

load_dotenv()


class UniversityAssistantAgent:

    def __init__(self):

        self.llm = ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0.3,
            max_tokens=1024,
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.web_search = DuckDuckGoSearchRun()

        self.tools = [
            retrieve_university_documents,
            self.web_search
        ]

        self.system_prompt = """
You are an intelligent AI assistant with access to two tools. Tool 1: retrieve_university_documents Use this tool whenever the user asks about: - university - attendance - examination - regulations - hostel - library - scholarship - placement - academic policies - campus rules Tool 2: DuckDuckGoSearchRun Use this tool whenever the user asks about anything NOT related to the university. Examples: Question: What is the attendance policy? → Use retrieve_university_documents Question: Who is the Chief Minister of Assam? → Use DuckDuckGoSearchRun Question: Latest AI news → Use DuckDuckGoSearchRun Question: Weather today → Use DuckDuckGoSearchRun Always decide which tool is appropriate. Never answer from memory if a tool can answer the question.
"""

        self.agent = create_agent(
            model=self.llm,
            tools=self.tools,
            system_prompt=self.system_prompt
        )

    def run_agent(self, question: str):

        response = self.agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": question
                    }
                ]
            }
        )

        return response["messages"][-1].content