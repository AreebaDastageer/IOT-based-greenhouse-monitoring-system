from flask import Flask, request, jsonify, render_template, session, redirect
import random
import threading
import time
import os
from ai_engine import analyze

app = Flask(__name__)

# 🔐 SECRET KEY (for login sessions)
app.secret_key = "greenhouse123"

# 👤 SIMPLE USER DATABASE (demo only)
users = {
    "admin@gmail.com": "1234"
}

# -----------------------------
# GLOBAL STATE
# -----------------------------
latest_data = {}
latest_ai = {}

history = {
    "temperature": [],
    "humidity": [],
    "soil": []
}

simulation_running = False
shutdown_flag = False

# -----------------------------
# SENSOR SIMULATION (BACKGROUND)
# -----------------------------
def sensor_loop():
    global latest_data, latest_ai

    while not shutdown_flag:

        if simulation_running:

            data = {
                "temperature": random.randint(20, 40),
                "humidity": random.randint(30, 90),
                "soil_moisture": random.randint(10, 100),
                "light": random.randint(100, 1000)
            }

            latest_data = data
            latest_ai = analyze(data)

            history["temperature"].append(data["temperature"])
            history["humidity"].append(data["humidity"])
            history["soil"].append(data["soil_moisture"])

            # keep last 20 values
            for key in history:
                history[key] = history[key][-20:]

        time.sleep(2)

# start background thread
def start_background():
    thread = threading.Thread(target=sensor_loop, daemon=True)
    thread.start()

if __name__ == "__main__":
    start_background()
    app.run(debug=True)

# -----------------------------
# LOGIN ROUTES
# -----------------------------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        if email in users and users[email] == password:
            session["user"] = email
            return redirect("/")

        return "❌ Invalid email or password"

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

# -----------------------------
# DASHBOARD (PROTECTED)
# -----------------------------
@app.route("/")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    return render_template("dashboard.html")

# -----------------------------
# API DATA
# -----------------------------
@app.route("/latest")
def latest():
    return jsonify({
        "sensor": latest_data,
        "ai": latest_ai,
        "history": history
    })

# -----------------------------
# CONTROL SYSTEM
# -----------------------------
@app.route("/start")
def start():
    global simulation_running
    simulation_running = True
    return {"status": "simulation started"}


@app.route("/stop")
def stop():
    global simulation_running
    simulation_running = False
    return {"status": "simulation stopped"}

# -----------------------------
# OPTIONAL FULL SHUTDOWN
# -----------------------------
@app.route("/exit")
def exit_server():
    global shutdown_flag
    shutdown_flag = True
    os._exit(0)

# -----------------------------
# RUN APP
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)