
from langchain_google_genai import ChatGoogleGenerativeAI

def generate_tests(code):

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )

    prompt = f"""
    Generate pytest test cases.

    Code:
    {code}
    """

    response = llm.invoke(prompt)

    return response.content