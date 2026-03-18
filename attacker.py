import threading
import requests
import time

TARGET_URL = "http://127.0.0.1:5000/"
TOTAL_THREADS = 150  

def attack(bot_id):
    while True:
        try:
            response = requests.get(TARGET_URL)
            if response.status_code == 403:
                print(f"🔴 Bot {bot_id} Blocked! Stopping.")
                break
            else:
                print(f"🟢 Bot {bot_id} Attack sent! Status: 200")
        except:
            print("Server Down.")
            break
        time.sleep(0.05) 


threads = []
print(f"--- LAUNCHING {TOTAL_THREADS} PARALLEL THREADS ---")


for i in range(TOTAL_THREADS):
    t = threading.Thread(target=attack, args=(i,))
    threads.append(t)
    t.start()