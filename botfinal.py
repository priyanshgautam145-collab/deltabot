import time
import random

RUNNING = True
BALANCE = 100.0  # Starting balance

def simulate_trade():
    global BALANCE
    trade_result = random.uniform(-5, 10)  # Random profit or loss
    BALANCE += trade_result
    return round(trade_result, 2), round(BALANCE, 2)

def main():
    global RUNNING
    print("Bot started. Press Ctrl+C to stop.")
    while RUNNING:
        trade, balance = simulate_trade()
        print(f"Trade Result: ${trade} | Total Balance: ${balance}")
        time.sleep(5)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("Bot stopped manually.") 
        import requests

ip = requests.get("https://api64.ipify.org").text
print(f"🔐 Your Render Server Public IP: {ip}")
