# Exercise 1: First AI Text Generator

# Step 1: Install transformers (run this in terminal)
# pip install transformers torch

# Step 2: Import the pipeline
from transformers import pipeline

# Step 3: Create a text generation pipeline (AI model)
generator = pipeline("text-generation")

# Step 4: Give the AI a prompt
prompt = "Artificial Intelligence is"

# Step 5: Generate text
result = generator(prompt)

# Step 6: Print the generated text
print(result[0]["generated_text"])