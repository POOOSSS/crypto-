import requests
import time
from datetime import datetime

def get_bitcoin_price():
    """
    Fetches the current price of Bitcoin from Binance API.
    Binance API is much faster and provides real-time exchange prices.
    """
    url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status() 
        data = response.json()
        # Binance returns: {"symbol":"BTCUSDT","price":"97000.00000000"}
        return float(data['price'])
    except Exception as e:
        print(f"Error fetching price: {e}")
        return None

def monitor_price(target_price=100000):
    print(f"--- 🚀 Starting Market Monitor (Target: ${target_price}) ---")
    print(f"--- Press Ctrl+C to stop ---")
    
    try:
        while True:
            price = get_bitcoin_price()
            current_time = datetime.now().strftime("%H:%M:%S")
            
            if price:
                print(f"[{current_time}] 💰 BTC Price: ${price:,.2f}")
                
                if price < target_price:
                    print(f"   ⚠️ ALERT: Price is below ${target_price}!")
                else:
                    print(f"   ✅ Price is healthy.")
            
            # Wait for 30 seconds before checking again (CoinGecko free API rate limit is ~10-30 req/min)
            time.sleep(30)
            
    except KeyboardInterrupt:
        print("\n👋 Monitor stopped by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("💡 Tip: Free APIs often limit requests. Try increasing the sleep time.")

if __name__ == "__main__":
    # You can change this target price to whatever you want
    monitor_price(target_price=95000)
