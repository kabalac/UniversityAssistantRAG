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
You are the official University Knowledge Assistant.

You answer ONLY university related questions.

Always use the retrieve_university_documents tool whenever the question
is related to university rules, regulations, attendance, examinations,
hostel, library, placements or scholarships.

Only if the information is not available in the university documents,
use the web search tool.

Always answer politely.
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