import anthropic

client = anthropic.Anthropic()

def ask_claude(user_message):
    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": user_message}
        ],
    )
    return response.content[0].text

if __name__ == "__main__":
    question = "What is vibecoding and why is it useful for beginners?"
    print(f"You asked: {question}")
    print("-" * 50)
    reply = ask_claude(question)
    print("Claude replied:")
    print(reply)