
# TASK 2: BUILD TEXT-TO-MATH AGENT

import ast
import operator
import sympy as sp

from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate


# -----------------------------------
# 1. Calculator Tool
# -----------------------------------

@tool
def calculator(expression: str) -> str:
    """
    Calculate mathematical expressions.
    Example: (500 * 20) / 100
    """

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.FloorDiv: operator.floordiv
    }

    def calculate(node):

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value

        elif isinstance(node, ast.BinOp):

            op_type = type(node.op)

            if op_type in operators:
                return operators[op_type](
                    calculate(node.left),
                    calculate(node.right)
                )

        elif isinstance(node, ast.UnaryOp):

            value = calculate(node.operand)

            if isinstance(node.op, ast.USub):
                return -value

            if isinstance(node.op, ast.UAdd):
                return value

        raise ValueError("Invalid mathematical expression")

    try:
        tree = ast.parse(expression, mode="eval")
        result = calculate(tree.body)

        return str(result)

    except Exception as e:
        return f"Calculation error: {e}"


# -----------------------------------
# 2. Algebra Solver Tool
# -----------------------------------

@tool
def solve_equation(equation: str) -> str:
    """
    Solve simple algebra equations.
    Example: 2*x + 5 = 15
    """

    try:

        left, right = equation.split("=")

        x = sp.Symbol("x")

        lhs = sp.sympify(left)
        rhs = sp.sympify(right)

        answer = sp.solve(lhs - rhs, x)

        return str(answer)

    except Exception as e:
        return f"Equation error: {e}"


# -----------------------------------
# 3. Load Ollama LLM
# -----------------------------------

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


# -----------------------------------
# 4. Define Tools
# -----------------------------------

tools = [
    calculator,
    solve_equation
]


# -----------------------------------
# 5. Create Agent Prompt
# -----------------------------------

prompt = PromptTemplate.from_template("""
You are a helpful Text-to-Math AI Agent.

You must use the calculator tool for all mathematical calculations,
including calculations written in natural language.

Never perform arithmetic mentally.

Rules:
1. Understand the user's question.
2. Identify the mathematical operation.
3. Use calculator for arithmetic calculations.
4. Use solve_equation for algebra equations.
5. Always provide the correct tool input.
6. Never write an Action without Action Input.
7. After receiving the tool result, explain the answer simply.

You have access to these tools:

{tools}

Available tool names: {tool_names}

Previous conversation:
{chat_history}

Use this exact format:

Question: The input question
Thought: Understand the mathematical problem.
Action: calculator
Action Input: Mathematical expression
Observation: Result from the tool.

Thought: I now know the final answer.
Final Answer: Explain the result simply.

Question: {input}

{agent_scratchpad}
""")


# -----------------------------------
# 6. Create LangChain Agent
# -----------------------------------

agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)


# -----------------------------------
# 7. Create Agent Executor
# -----------------------------------

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=5
)


# -----------------------------------
# 8. Function to Ask Questions
# -----------------------------------

def ask_math_question(question, chat_history=""):

    response = agent_executor.invoke({
        "input": question,
        "chat_history": chat_history
    })

    return response["output"]


# -----------------------------------
# 9. Test the Agent
# -----------------------------------

if __name__ == "__main__":

    print("\nTEXT-TO-MATH AI AGENT")
    print("------------------------")

    question = input("\nEnter your math question: ")

    answer = ask_math_question(question)

    print("\nFinal Answer:")
    print(answer)
