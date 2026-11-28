from flask import Flask, render_template
from flask_socketio import SocketIO, emit

from cosmos import runDemo

import os

app = Flask(__name__)

socket = SocketIO(
    app,
    cors_allowed_origins="*",
    transports=["websocket", "polling"],
    async_mode="threading",
)

@app.route("/")
def index():
    return render_template("index.html")


@socket.on("start", namespace="/cosmos-db-nosql")
def start(data):
    emit("run_status", {"status": "running"})
    emitOutput("Starting Cosmos DB demo...")
    try:
        runDemo(emitOutput)
    except Exception as error:
        emitOutput(f"Error:\t{error}")
        emit("run_status", {"status": "error"})
    else:
        emit("run_status", {"status": "complete"})


def emitOutput(message, isCode=False):
    emit("new_message", {"message": message, "code": isCode})


if __name__ == "__main__":
    socket.run(
        app,
        port=os.getenv("PORT", default=5000),
        debug=os.getenv("DEBUG", "False").lower() in {"1", "true", "yes"},
    )
