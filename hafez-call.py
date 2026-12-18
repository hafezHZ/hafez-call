
from flask import Flask, render_template_string, jsonify, request
import secrets
import string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HAFEZ CALL</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    min-height: 100vh;
    background: #101010;
    color: #eee;
    font-family: Arial, sans-serif;
}
header {
    height: 75px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 7%;
    border-bottom: 1px solid #393020;
}
.logo {
    color: #d6aa48;
    font-size: 24px;
    font-weight: bold;
    letter-spacing: 2px;
}
.status { color: #aaa; font-size: 13px; }
main {
    min-height: calc(100vh - 75px);
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 30px 16px;
}
.panel {
    width: 100%;
    max-width: 470px;
    padding: 35px;
    background: #1b1b1b;
    border: 1px solid #80632e;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0 15px 50px #0008;
}
h1 {
    color: #d6aa48;
    font-size: 32px;
    margin: 0 0 12px;
}
.description {
    color: #aaa;
    line-height: 1.7;
    margin-bottom: 28px;
}
button, input {
    width: 100%;
    padding: 15px;
    margin-top: 12px;
    border-radius: 9px;
    font-size: 16px;
}
button {
    border: 0;
    background: #c49a3a;
    color: #111;
    font-weight: bold;
    cursor: pointer;
}
button:hover { background: #e0b957; }
input {
    background: #111;
    color: white;
    border: 1px solid #66502b;
    text-align: center;
    outline: none;
}
.secondary {
    background: #292929;
    color: #e0bd69;
    border: 1px solid #80632e;
}
#message {
    color: #e0bd69;
    margin-top: 22px;
    min-height: 24px;
    overflow-wrap: anywhere;
}
footer {
    color: #666;
    font-size: 12px;
    margin-top: 25px;
}
@media(max-width: 480px) {
    header { padding: 0 18px; }
    .panel { padding: 25px 18px; }
    h1 { font-size: 27px; }
}
</style>
</head>
<body>
<header>
    <div class="logo">HAFEZ CALL</div>
    <div class="status">LOCAL NETWORK EDITION</div>
</header>

<main>
    <section class="panel">
        <h1>Welcome</h1>
        <p class="description">
            Connect with people through simple and secure meetings.
        </p>

        <button id="create">Create Meeting</button>

        <input id="room" maxlength="8"
               placeholder="Enter 8-digit meeting code"
               inputmode="numeric">

        <button class="secondary" id="join">Join Meeting</button>

        <div id="message">Ready to connect.</div>
        <footer>HAFEZ CALL · Built with Python</footer>
    </section>
</main>

<script>
const message = document.getElementById("message");
const room = document.getElementById("room");

document.getElementById("create").addEventListener("click", async () => {
    message.textContent = "Creating meeting...";

    try {
        const response = await fetch("/api/create-room", {
            method: "POST"
        });
        const data = await response.json();

        if (!response.ok) throw new Error(data.error);

        room.value = data.code;
        message.textContent =
            "Demo room created: " + data.code +
            ". Live calling is not connected yet.";
    } catch (error) {
        message.textContent = "Could not create meeting.";
    }
});

document.getElementById("join").addEventListener("click", async () => {
    const code = room.value.trim();

    if (!/^[0-9]{8}$/.test(code)) {
        message.textContent = "Enter a valid 8-digit code.";
        return;
    }

    try {
        const response = await fetch("/api/join-room", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({code: code})
        });

        const data = await response.json();
        message.textContent = data.message;
    } catch (error) {
        message.textContent = "Connection error.";
    }
});
</script>
</body>
</html>
"""


@app.route("/")
def home():
    return """
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>HAFEZ</title>
        <style>
            body {
                background: #101010; color: white;
                font-family: Arial; text-align: center;
                padding: 80px 15px;
            }
            h1 { color: #d6aa48; }
            a {
                display: inline-block; margin-top: 25px;
                padding: 15px 28px; background: #c49a3a;
                color: #111; text-decoration: none;
                border-radius: 9px; font-weight: bold;
            }
        </style>
    </head>
    <body>
        <h1>HAFEZ</h1>
        <p>Welcome to the HAFEZ platform.</p>
        <a href="/hafez-call">Open HAFEZ CALL</a>
    </body>
    </html>
    """


@app.route("/hafez-call")
def hafez_call():
    return render_template_string(PAGE)


@app.route("/api/create-room", methods=["POST"])
def create_room():
    code = "".join(secrets.choice(string.digits) for _ in range(8))
    return jsonify({"code": code})


@app.route("/api/join-room", methods=["POST"])
def join_room():
    data = request.get_json(silent=True) or {}
    code = str(data.get("code", ""))

    if len(code) != 8 or not code.isdigit():
        return jsonify({"error": "Invalid room code"}), 400

    return jsonify({
        "message": "Code received. Live meeting server is not connected yet."
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=2027)
