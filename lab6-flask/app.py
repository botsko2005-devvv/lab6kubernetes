from flask import Flask
import os
app = Flask(__name__)

@app.route('/')
def home():
    return os.getenv("APP_MSG", "Version 2.0 - Hello from Flask app on Kubernetes!")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
