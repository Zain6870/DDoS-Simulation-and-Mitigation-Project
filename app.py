from flask import Flask, render_template, jsonify, request
import time

app = Flask(__name__)


visitor_counts = {}
BLOCKED_IPS = []
TOTAL_BLOCKED_REQUESTS = 0

@app.route('/')
def home():
    ip = request.remote_addr
    
   
    if ip in BLOCKED_IPS:
        global TOTAL_BLOCKED_REQUESTS
        TOTAL_BLOCKED_REQUESTS += 1
        return "<h1>⛔ BLOCKED: Access Denied</h1>", 403

    
    current_time = time.time()
    if ip not in visitor_counts:
        visitor_counts[ip] = []
    
    
    visitor_counts[ip] = [t for t in visitor_counts[ip] if current_time - t < 10]
    visitor_counts[ip].append(current_time)

    
    if len(visitor_counts[ip]) > 50:
        if ip not in BLOCKED_IPS:
            BLOCKED_IPS.append(ip)
            print(f"!!! BLOCKING ATTACKER: {ip} !!!")
            return "<h1>⛔ BLOCKED</h1>", 403

    return render_template('index.html')

@app.route('/stats')
def stats():
    global visitor_counts
    current_time = time.time()
    
    
    for ip in list(visitor_counts.keys()):
        visitor_counts[ip] = [t for t in visitor_counts[ip] if current_time - t < 10]

    
    total_load = sum(len(v) for v in visitor_counts.values())
    cpu_sim = min(100, total_load) 
    
    
    if len(BLOCKED_IPS) > 0:
        status = "Under Attack"
    else:
        status = "Healthy"
        
    return jsonify({
        "status": status,
        "blocked_count": TOTAL_BLOCKED_REQUESTS,
        "cpu": cpu_sim
    })


@app.route('/reset')
def reset():
    global BLOCKED_IPS, visitor_counts, TOTAL_BLOCKED_REQUESTS
    BLOCKED_IPS = []
    visitor_counts = {}
    TOTAL_BLOCKED_REQUESTS = 0
    return "System Reset"


if __name__ == '__main__':
    app.run(threaded=True, port=5000)