import openai
openai.api_key = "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"

def chat_with_gpt(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            break
        
        response = chat_with_gpt(user_input)
        print("Chatbot:", response)