from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    message = os.getenv("APP_MESSAGE", "Hello Kubernetes!")
    return f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Kubernetes Lab 6</title>
    </head>
    <body style="background:#e8f0fe; text-align:center; font-family:Arial;">
        <h1>Лабораторна робота №6</h1>
        <h2>Flask + Docker + Kubernetes</h2>
        <p>{message}</p>
        <p>Version 2.0</p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)