
from langchain_google_genai import ChatGoogleGenerativeAI

def generate_code(requirement):

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )

    prompt = f"""
    You are a Senior Software Engineer.

    Requirement:
    {requirement}

    Generate production-ready code.
    Add comments.
    """

    response = llm.invoke(prompt)

    return response.content