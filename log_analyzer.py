import requests
import json
import time

# 1. Connection settings (copy the URL from Colab output and paste it here)
Base_URL = 'https://pete-unempowered-fiendishly.ngrok-free.dev/'
API_URL = Base_URL + "classify" 

# 2. Log file and analysis settings
LOG_FILE_PATH = "zimbra_24_train.log"  # Updated to Zimbra log file
CATEGORY = "Zimbra SMTP & Auth Logs"   # Category that appears in the prompt
BATCH_SIZE = 15  # Number of lines per analysis (Batch)

def run_analysis():
    print(f"Starting deep analysis process...")
    
    try:
        with open(LOG_FILE_PATH, 'r', encoding='utf-8') as f:
            # Take a sample of 150 lines (10 batches) for testing instead of the whole file
            lines = f.readlines()[:150]
            
        total_batches = (len(lines) + BATCH_SIZE - 1) // BATCH_SIZE
        print(f"Loaded {len(lines)} lines. They will be divided into {total_batches} batches.")

        for i in range(0, len(lines), BATCH_SIZE):
            batch_lines = "".join(lines[i:i + BATCH_SIZE])
            
            # Prepare the request for the server
            payload = {
                "log_line": batch_lines,
                "category": CATEGORY
            }
            
            try:
                # Send the request to Colab
                response = requests.post(API_URL, json=payload, timeout=120)
                
                if response.status_code == 200:
                    analysis = response.json().get("analysis", "No analysis returned")
                    
                    print(f"\n" + "="*60)
                    print(f"Analyzing batch number {(i // BATCH_SIZE) + 1} of {total_batches}:")
                    print(analysis)
                    print("="*60)
                else:
                    print(f"Server error: {response.status_code} - {response.text}")
            
            except requests.exceptions.Timeout:
                print("Server took too long (Timeout). The batch might be too large.")
            except Exception as e:
                print(f"Connection failed: {e}")

            # Small delay to avoid high GPU pressure on Colab
            time.sleep(2)

    except FileNotFoundError:
        print(f"File not found: {LOG_FILE_PATH}")

if __name__ == "__main__":
    run_analysis()