import requests
import json

# Telegram bot token
BOT_TOKEN = "8500640799:AAHyfGUM9sVWYtOfETGNSphqtmAQXa-b19o"

# Telegram Bot API endpoint to get bot information
API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/getMe"

print("Testing Telegram bot token...")
print(f"API URL: {API_URL.replace(BOT_TOKEN, 'TOKEN_HIDDEN')}")
print("-" * 50)

try:
    # Make request to Telegram API
    response = requests.get(API_URL, timeout=10)
    
    # Check if request was successful
    if response.status_code == 200:
        data = response.json()
        
        if data.get("ok"):
            bot_info = data.get("result", {})
            print("[SUCCESS] Bot token is VALID and CONNECTED!")
            print("\nBot Information:")
            print(f"  Bot ID: {bot_info.get('id')}")
            print(f"  Bot Username: @{bot_info.get('username')}")
            print(f"  Bot Name: {bot_info.get('first_name')}")
            if bot_info.get('can_join_groups'):
                print(f"  Can join groups: Yes")
            if bot_info.get('can_read_all_group_messages'):
                print(f"  Can read all group messages: Yes")
            if bot_info.get('supports_inline_queries'):
                print(f"  Supports inline queries: Yes")
        else:
            print("[FAILED] Bot token test FAILED!")
            print(f"Error: {data.get('description', 'Unknown error')}")
    else:
        print(f"[ERROR] HTTP Error: {response.status_code}")
        print(f"Response: {response.text}")
        
except requests.exceptions.RequestException as e:
    print(f"[ERROR] Connection Error: {str(e)}")
    print("Please check your internet connection.")
except Exception as e:
    print(f"[ERROR] Unexpected Error: {str(e)}")
