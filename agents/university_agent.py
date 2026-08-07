from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun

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

    def is_university_question(self, question: str):

        prompt = f"""
Classify the following question.

Reply ONLY with:

university
or
web

Question:
{question}
"""

        response = self.llm.invoke(prompt)

        return response.content.strip().lower()

    def run_agent(self, question: str):

        route = self.is_university_question(question)

        # ---------- UNIVERSITY ----------
        if route == "university":

            docs = retrieve_university_documents.invoke(
                {"query": question}
            )

            prompt = f"""
You are the University's AI Assistant.

Answer ONLY from the university documents.

Documents:

{docs}

Question:

{question}

Keep the answer concise.
"""

            answer = self.llm.invoke(prompt).content

            return {
                "answer": answer,
                "source_type": "rag"
            }

        # ---------- WEB ----------
        web_result = self.web_search.run(question)

        prompt = f"""
Answer the user's question using the following web search result.

Web Result:

{web_result}

Question:

{question}

Keep the answer concise.
"""

        answer = self.llm.invoke(prompt).content

        return {
            "answer": answer,
            "source_type": "web"
        }