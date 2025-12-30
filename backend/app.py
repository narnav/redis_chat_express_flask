from flask import Flask
import redis
import threading

app = Flask(__name__)

r = redis.Redis(host='localhost', port=6379, decode_responses=True)
pubsub = r.pubsub()

def listen():
    try:
        pubsub.subscribe("chat")
        for message in pubsub.listen():
            if message["type"] == "message":
                print("Flask received:", message["data"])
    except  Exception as e: 
        print (f"Error {e}")

# Run listener in background
threading.Thread(target=listen, daemon=True).start()

@app.route("/send")
def send():
    r.publish("chat", "Hello from Flask!")
    return "Message sent from Flask"

app.run(port=5000,debug=True)
