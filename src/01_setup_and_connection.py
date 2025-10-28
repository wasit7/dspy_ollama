# --- Welcome to the DSPy Agent Workshop! ---
#
# This first script is a "smoke test" to ensure your entire environment is set up correctly.
# We will perform the most basic DSPy operation:
# 1. Import DSPy.
# 2. Configure it to connect to our local Ollama server.
# 3. Run a simple prediction to confirm the connection works.
#
# If this script runs successfully, you're ready for the rest of the workshop!

import dspy

# --- Step 1: Configure the Language Model ---
#
# DSPy needs to know which Language Model (LM) to use. We'll configure it to use
# the `OllamaLocal` client, which is designed to work with Ollama.
#
# - `model`: We specify 'llama3', which is the model we downloaded in the setup instructions.
# - `base_url`: This is the critical part for our Docker setup. 'http://ollama:11434' tells
#   DSPy to connect to the service named 'ollama' on port 11434. Docker's internal networking
#   handles resolving 'ollama' to the correct container's IP address.
# - `max_tokens`: It's good practice to set a reasonable limit on the output length.
llm = dspy.OllamaLocal(
    model='llama3',
    base_url='http://ollama:11434',
    max_tokens=2000
)

# This command sets the configured LM as the default for all DSPy operations.
dspy.settings.configure(lm=llm)

print("Successfully configured DSPy to connect to Ollama.")

# --- Step 2: Run a Simple Prediction ---
#
# Now, let's use the configured LM to do something.
# `dspy.Predict` is the simplest DSPy module. It takes a "Signature" and
# returns a prediction.
#
# A Signature is a declarative specification of a task. Here, we use a simple
# string format: 'question -> answer'. This tells DSPy that the input field is named
# 'question' and the output field is named 'answer'.

# Create a predictor instance with our simple signature.
simple_predict = dspy.Predict('question -> answer')

# Let's ask a question relevant to our setup.
question = "What are the top 3 benefits of using Docker for local AI development?"

# Call the predictor. DSPy handles formatting the prompt, sending it to Ollama,
# and parsing the response.
response = simple_predict(question=question)

# The response object has attributes corresponding to the output fields of the signature.
print("\n--- Question ---")
print(question)
print("\n--- LLM Response ---")
print(response.answer)

# --- Success! ---
#
# You've just run your first DSPy program using a local LLM managed by Docker.
#
# Key takeaways:
# - DSPy abstracts away the raw API calls to the LLM.
# - The Docker network makes communication between the Jupyter and Ollama containers seamless.
# - You can now focus on building AI programs without worrying about the underlying infrastructure.
#
# In the next script, we'll dive into the core concepts of DSPy: Signatures and Modules.
