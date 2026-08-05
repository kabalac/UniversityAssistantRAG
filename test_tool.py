from tools.rag_tools import retrieve_university_documents

response = retrieve_university_documents.invoke(
    "What is the minimum attendance required?"
)

print("\nRetrieved Documents:\n")

for doc in response:
    print("=" * 60)
    print(doc.page_content)