
from code_agent import generate_code
from test_agent import generate_tests
from review_agent import review_code
from documentation_agent import create_docs

def software_development_pipeline(requirement):

    code = generate_code(requirement)

    tests = generate_tests(code)

    review = review_code(code)

    docs = create_docs(code)

    return {
        "code": code,
        "tests": tests,
        "review": review,
        "docs": docs
    }