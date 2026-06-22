

from langchain_google_genai import ChatGoogleGenerativeAI

def review_code(code):

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )

    prompt = f"""
    Review this code.

    Mention:

    1. Strengths
    2. Weaknesses
    3. Improvements

    {code}
    """

    response = llm.invoke(prompt)

    return response.content