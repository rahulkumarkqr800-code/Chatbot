import openai

client = openai.OpenAI(api_key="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")  # Replace with your actual key

def chat_with_gpt(prompt):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            break

        response = chat_with_gpt(user_input)
        print("Chatbot:", response)

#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        
