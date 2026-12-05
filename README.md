
# 🧮 Text-to-Math AI Agent

## 📌 Project Overview

The Text-to-Math AI Agent is an AI-powered application that understands mathematical word problems, breaks them into smaller steps, performs calculations using tools, and provides the final answer.

This project uses LangChain to build an AI Agent and Ollama to run the Qwen2.5 model locally.

## 🎯 Objectives

- Understand mathematical word problems.
- Convert natural language questions into mathematical operations.
- Break complex problems into smaller steps.
- Perform calculations using a Calculator Tool.
- Solve simple algebra equations.
- Generate accurate and understandable answers.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | Building AI Agents |
| Ollama | Running LLM locally |
| Qwen2.5:3b | Language model |
| SymPy | Solving algebra equations |
| AST | Evaluating mathematical expressions |
| Operator | Performing arithmetic operations |

## 📂 Project Structure

```text
Text-to-Math-Agent/
│
└── text_to_math/
    │
    ├── __init__.py
    ├── prompts.py
    └── Task2.py
│
└── README.md
```

## 📦 Installation

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open Project Folder

```bash
cd Text-to-Math-Agent
```

### Step 3: Install Required Libraries

```bash
pip install langchain langchain-ollama sympy
```

### Step 4: Install Ollama

Download Ollama:

https://ollama.com

### Step 5: Download Qwen Model

```bash
ollama pull qwen2.5:3b
```

### Step 6: Run Ollama

```bash
ollama run qwen2.5:3b
```

## 🚀 How to Run the Project

Open the terminal in the main project directory.

Run:

```bash
python -m text_to_math.Task2
```

Enter a mathematical word problem when prompted.

## ⚙️ Working Process

1. User enters a mathematical question.
2. Ollama's Qwen model understands the question.
3. LangChain Agent identifies the required operation.
4. Agent selects the appropriate tool.
5. Calculator Tool performs arithmetic calculations.
6. Algebra Solver solves mathematical equations.
7. Agent returns the final answer.

## 🔧 Tools Implemented

### 1. Calculator Tool

The calculator tool performs mathematical operations such as:

- Addition
- Subtraction
- Multiplication
- Division
- Power
- Modulus

Example:

```python
calculator("(500 * 20) / 100")
```

Output:

```text
100.0
```

### 2. Algebra Solver Tool

The algebra solver uses SymPy to solve simple equations.

Example:

```python
solve_equation("2*x + 5 = 15")
```

Output:

```text
[5]
```

## 🧪 Test Cases

### Test Case 1: Arithmetic Problem

**Input:**

```text
Rahul has 100 rupees.
He spends 30 rupees.
How much money is left?
```

**Expected Output:**

```text
70 rupees
```

### Test Case 2: Percentage Problem

**Input:**

```text
A product costs 500 rupees.
Calculate a 20% discount.
```

**Expected Output:**

```text
Discount = 100 rupees
```

### Test Case 3: Algebra Problem

**Input:**

```text
Solve 2*x + 5 = 15
```

**Expected Output:**

```text
x = 5
```

## 🧠 Important Concepts

- Large Language Models (LLM)
- AI Agents
- LangChain
- ReAct Agent
- Prompt Engineering
- Tool Calling
- Mathematical Reasoning
- Local LLM using Ollama
- Python Functions
- Algebra using SymPy

## 🌟 Key Features

- Runs locally using Ollama.
- Uses Qwen2.5 language model.
- Performs calculations using external tools.
- Solves simple algebra equations.
- Understands natural language mathematical questions.
- Uses LangChain ReAct Agent architecture.

## 🔮 Future Improvements

- Add Streamlit web application.
- Maintain conversation history.
- Implement session state.
- Add support for complex mathematical problems.
- Add more mathematical tools.

## 👨‍💻 Author

**Swapnil Budake**

GitHub: https://github.com/swapnil6362947231

---

⭐ If you find this project useful, consider giving it a star!
