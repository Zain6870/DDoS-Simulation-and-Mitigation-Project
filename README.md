# Parallel DDoS Attack and Mitigation System

This is my final project demonstrating how parallel computing can be used in network stress-testing, and how servers can defend against it in real-time. 

Instead of just theorizing about DDoS attacks, I wanted to build a localized simulation to see the impact of multi-threading on a server's CPU, and then write a custom algorithm to block the attack.

### Dashboard Previews
**1. Normal Server Health**
![Before Attack](BeforeAttack.png)

**2. Server Under Parallel DDoS Attack**
![During Attack](DuringAttack.png)

**3. Automated Firewall Mitigation**
![Attack Blocked](AttackBlocked.png)

## How it works

The project is split into two main parts:
1. **The Attacker:** A Python script that uses the `threading` library to spawn 150 concurrent "bots." These threads hit the server with HTTP GET requests simultaneously to simulate a high-load environment.
2. **The Defender (Flask Server):** A web server that tracks incoming traffic. I wrote a rate-limiting firewall that tracks requests per IP. If an IP sends more than 50 requests in a 10-second window, it gets permanently added to a blocklist (returning a 403 error).

There is also a live frontend dashboard built with HTML/JS that polls the server every second to visualize the attack status, simulated CPU load, and the number of blocked requests.

## Tech Stack
* **Python 3** (Flask, threading, requests, time)
* **Frontend:** HTML, CSS, Vanilla JS (Fetch API)

## How to run it locally

You'll need two terminal windows open to run the simulation properly.

1. First, install the required libraries:
   ```bash
   pip install -r requirements.txt
2. In the first terminal, start the server: `python app.py`
3. In a second terminal, launch the attack: `python attacker.py`
4. Watch the dashboard at `http://127.0.0.1:5000` to see the automated firewall neutralize the threads!
