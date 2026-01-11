import openai

# Apni API key yahan daalo
openai.api_key = " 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"

# User ka input
user_input = input("You: ")

# OpenAI se response
response = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",  # Ya "gpt-3.5-turbo" agar GPT-4 access nahi hai
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": user_input}
    ]
)

# Output print karo
print("AI:", response['choices'][0]['message']['content'])