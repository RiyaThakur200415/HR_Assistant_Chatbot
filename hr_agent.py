from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from datetime import datetime

llm = ChatOllama(model="qwen2.5:3b")

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_db = FAISS.load_local(
    "hr_vector_db",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)


@tool
def experience_calculator(start_year: int) -> str:
    """Calculate candidate experience"""
    return f"{datetime.now().year - start_year} years"


@tool
def eligibility_checker(skills: str) -> str:
    """Check candidate eligibility"""

    required = {
        "python",
        "sql",
        "git"
    }

    candidate = {
        skill.strip().lower()
        for skill in skills.split(",")
    }

    missing = required - candidate

    if not missing:
        return "Eligible"

    return f"Not Eligible. Missing: {', '.join(missing)}"


@tool
def company_policy_search(question: str) -> str:
    """Search company policy"""

    docs = retriever.invoke(question)

    context = "\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = f"""
    Answer only from context.

    Context:
    {context}

    Question:
    {question}
    """

    return llm.invoke(prompt).content


@tool
def interview_question(skills: str) -> str:
    """Generate interview questions"""

    prompt = f"""
    Generate 5 interview questions for:
    {skills}
    """

    return llm.invoke(prompt).content


tools = [
    experience_calculator,
    eligibility_checker,
    company_policy_search,
    interview_question
]

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are an HR Recruitment Assistant.

            Use tools whenever required.

            For leave policy, company policy,
            notice period, benefits,
            always use company_policy_search.
            """
        ),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)

agent = create_tool_calling_agent(
    llm,
    tools,
    prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)


def ask_agent(query):
    response = agent_executor.invoke(
        {"input": query}
    )

    return response["output"]