# --- DSPy Core Concepts: Signatures and Modules ---
#
# In this script, we'll explore the two fundamental building blocks of any DSPy program:
#
# 1.  **Signatures**: These are declarative specifications of a task. They define the
#     inputs your AI needs and the outputs it should produce, along with helpful
#     descriptions. They define *what* the AI should do, not *how*.
#
# 2.  **Modules**: These are the building blocks of your AI program's logic. They
#     use Signatures to call the language model and define *how* to solve a problem.
#     The `dspy.Predict` we used before is the simplest type of Module.
#
# We will also intentionally demonstrate a **baseline failure**. This is a critical
# step in AI engineering: understand where a simple approach fails to motivate the
# need for more sophisticated solutions.

import dspy

# --- Environment Setup (Same as before) ---
# We'll re-establish our connection to the Ollama LLM.
llm = dspy.OllamaLocal(model='llama3', base_url='http://ollama:11434', max_tokens=2000)
dspy.settings.configure(lm=llm)

# --- The Task: Solving a Math Word Problem ---
#
# Our goal is to build an AI that can solve a math word problem.
# A naive approach would be to ask the LLM for the final answer directly.
# However, a more robust approach is to have the AI first generate the
# mathematical *expression* needed to solve the problem.
#
# Let's define this task using a DSPy Signature.

class MathTask(dspy.Signature):
    """Given a math word problem, provide the numerical expression to solve it."""

    # InputField defines an input to our task.
    word_problem = dspy.InputField(desc="A word problem that requires a mathematical calculation.")

    # OutputField defines the expected output. The `desc` helps the LLM understand
    # what format we expect. This is a form of "prompting via docstrings."
    expression = dspy.OutputField(desc="A valid Python numerical expression, e.g., '5 * 3' or '(100 - 20) / 4'.")

# --- Attempting a Solution with a Simple Module ---
#
# We'll use the `dspy.Predict` module again. It takes a Signature and creates a simple
# "prompt-and-response" interaction with the LLM.

# Create an instance of the Predict module using our MathTask signature.
generate_expression = dspy.Predict(MathTask)

# Now, let's give it a problem that requires multiple steps of reasoning.
problem = "I started with 5 apples. I bought 3 more boxes, and each box contains 12 apples. How many apples do I have in total?"

# Let's run our module on this problem.
result = generate_expression(word_problem=problem)

print("--- The Word Problem ---")
print(problem)
print("\n--- LLM's Generated Expression ---")
print(result.expression)


# --- Analyzing the Baseline Failure ---
#
# Run this script and look at the output for "LLM's Generated Expression".
# You might see a few different types of (likely) failures:
#
# 1.  **Correct Answer, Wrong Format**: The LLM might output the final number (e.g., "41")
#     instead of the expression '5 + (3 * 12)'. It solved the problem but didn't follow
#     our instructions.
#
# 2.  **Incorrect Expression**: The LLM might output a plausible but wrong expression, like
#     '5 + 3 * 12'. It missed the order of operations or the logic.
#
# 3.  **Chatty Response**: The LLM might respond with a full sentence, like "The expression
#     to solve this is 5 + 3 * 12."
#
# This is a classic **zero-shot failure**. We've asked the model to do two things at once:
# deconstruct the word problem's logic AND format the output correctly. This is often
# too much for an LLM to handle reliably in a single step.
#
# This failure is a good thing! It teaches us a valuable lesson: complex problems
# often need to be broken down into smaller, more manageable steps.
#
# In the next script, we'll introduce **Agents** and **Tools** to solve this problem
# in a much more robust and structured way.
