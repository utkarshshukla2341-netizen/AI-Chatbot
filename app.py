from flask import Flask, render_template, request, jsonify

# Create Flask application
app = Flask(__name__)

# Chatbot response function
def get_response(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! Welcome to our AI Chatbot. How can I help you?"

    elif "your name" in message:
        return "I am your AI-Powered Chatbot!"

    elif "how are you" in message:
        return "I am doing great! Thanks for asking."

    elif "bye" in message:
        return "Goodbye! Have a great day!"

    elif "help" in message:
        return "Sure! I am here to help you."

    else:
        return "Sorry, I don't understand that yet. Please try another question."


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Receive message and send response
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    response = get_response(user_message)

    return jsonify({"response": response})


# Run application
if __name__ == "__main__":
    app.run(debug=True)