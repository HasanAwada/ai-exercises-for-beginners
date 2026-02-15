# Exercise 2: Interactive AI Generator (Clean Version - No Warnings)
# Step 1: Install transformers (run this in terminal)
# pip install transformers torch

from transformers import pipeline

print("Loading AI model...")

# Create the generator
generator = pipeline("text-generation", model="gpt2")

print("AI is ready!\n")

# Ask the user for a topic
user_topic = input("Enter a topic for the AI to write about: ")

# Create the prompt
prompt = f"Write a short paragraph about {user_topic}:"

# Generate text (UPDATED parameters)
results = generator(
    prompt,
    max_new_tokens=50,      # NEW (replaces max_length)
    temperature=0.9,
    num_return_sequences=2,
    pad_token_id=50256      # Fixes the padding warning
)

# Print outputs
print("\nAI Generated Text:\n")

for i, result in enumerate(results):
    print(f"Output {i+1}:")
    print(result["generated_text"])
    print("-" * 50)