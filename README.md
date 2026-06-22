# AI Software Development Agent

## Overview

AI Software Development Agent is a multi-agent AI application that automates key stages of the software development lifecycle.

The system accepts a software requirement from the user and uses multiple specialized AI agents to:

* Generate source code
* Create unit tests
* Review generated code
* Generate project documentation

The project is built using:

* Python
* Streamlit
* LangChain
* Google Gemini

This project demonstrates Agentic AI concepts where multiple AI agents collaborate to solve a complex task.

---

## Architecture

User Requirement

↓

Streamlit UI

↓

Manager Agent

↓

Code Agent

↓

Test Agent

↓

Review Agent

↓

Documentation Agent

↓

Final Output

---

## Features

### Code Generation

The Code Agent converts user requirements into executable source code.

Example:

Input:

Build a calculator in Python

Output:

Python calculator application with functions and comments.

---

### Test Case Generation

The Test Agent automatically generates unit tests for the generated code.

Benefits:

* Improves reliability
* Supports automated testing
* Reduces manual effort

---

### Code Review

The Review Agent analyzes generated code and provides:

* Strengths
* Weaknesses
* Suggestions

This simulates a real software code review process.

---

### Documentation Generation

The Documentation Agent creates documentation including:

* Project Overview
* Installation Steps
* Usage Instructions
* Feature Descriptions

---

## Tech Stack

Frontend:

* Streamlit

Backend:

* Python

LLM:

* Google Gemini

Framework:

* LangChain

Environment Management:

* Python Virtual Environment

---

## Project Structure

AI_Software_Development_Agent

├── app.py

├── .env

├── README.md

├── PROJECT_EXPLANATION.md

│

├── agents

│ ├── manager_agent.py

│ ├── code_agent.py

│ ├── test_agent.py

│ ├── review_agent.py

│ └── documentation_agent.py

---

## Installation

Clone Repository

git clone <repository_url>

Move into Project Folder

cd AI_Software_Development_Agent

Create Virtual Environment

python3 -m venv venv

Activate Environment

source venv/bin/activate

Install Dependencies

pip install streamlit langchain langchain-google-genai python-dotenv

---

## Environment Variables

Create a .env file

GOOGLE_API_KEY=YOUR_GEMINI_API_KEY

---

## Running the Application

streamlit run app.py

Application URL

http://localhost:8501

---

## Example Workflow

User Requirement

Create a Student Management System

↓

Code Agent Generates Source Code

↓

Test Agent Creates Unit Tests

↓

Review Agent Performs Analysis

↓

Documentation Agent Creates README

↓

Results Displayed in Streamlit

---

## Future Enhancements

* LangGraph Integration
* Memory Agent
* Bug Fix Agent
* Security Review Agent
* Architecture Agent
* GitHub Integration
* Docker Deployment
* Multi-LLM Support
* Autonomous Debugging Agent

---

## Skills Demonstrated

* Agentic AI
* Large Language Models
* Prompt Engineering
* LangChain
* Gemini API
* Multi-Agent Systems
* Streamlit Development
* Python Development
* Software Development Lifecycle Automation

---

## Author

Developed as an Agentic AI project to automate software development tasks using multiple AI agents.
