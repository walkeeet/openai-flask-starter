import os

from flask import Flask, jsonify, render_template, request
from openai import OpenAI

app = Flask(__name__)

client = OpenAI()


def ai_bot_response(prompt, conversation_history=None):
    messages = [{"role": "system", "content": "You are a helpful assistant."}]
    
    # 添加对话历史
    if conversation_history:
        for message in conversation_history:
            messages.append(message)
    
    # 添加当前用户输入
    messages.append({"role": "user", "content": prompt})
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages,
        max_tokens=300,
        temperature=0.7,
    )
    return response.choices[0].message.content.strip()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def get_response():
    data = request.json
    user_input = data.get("user_input")
    conversation_history = data.get("conversation_history", [])
    bot_response = ai_bot_response(user_input, conversation_history)
    return jsonify({"response": bot_response})


if __name__ == "__main__":
    app.run(debug=True, port=os.getenv("HTTP_PORT", 5000))
