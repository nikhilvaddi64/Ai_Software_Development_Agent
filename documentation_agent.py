
from langchain_google_genai import ChatGoogleGenerativeAI

def create_docs(code):

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )

    prompt = f"""
    Create complete README.

    Code:
    {code}
    """

    response = llm.invoke(prompt)

    return response.content