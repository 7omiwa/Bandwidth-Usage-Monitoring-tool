import argparse
import os
from datetime import datetime, timedelta
from reporter import fetcher, analyzer, formatter

# Configuration (Move these to config.yaml later)
API_URL = "http://192.168.5.130:8400/RestAPI/v1/search"                 # Specify your API URL
TOKEN = "njy5oge1mgytztuxnc00ntbkltllytetmwyxndizntzjmmrm"              # Specify your API TOKEN

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--minutes", type=int, default=30)
    args = parser.parse_args()

    # 1. Setup Time
    end_ms = int(datetime.now().timestamp() * 1000)
    start_ms = int((datetime.now() - timedelta(minutes=args.minutes)).timestamp() * 1000)

    # 2. Fetch
    print("[*] Fetching data...")
    raw_logs = fetcher.fetch_logs(API_URL, TOKEN, start_ms, end_ms)

    # 3. Analyze
    print("[*] Analyzing traffic...")
    top_data, summary = analyzer.process_traffic(raw_logs, limit=args.top)

    # 4. Format
    if top_data:
        os.makedirs("output", exist_ok=True)
        formatter.generate_csv(top_data, "output/report.csv")
        formatter.generate_html(top_data, summary, f"{args.minutes}m", "output/report.html")
        print(f"[+] Reports generated in /output folder.")
    else:
        print("[-] No data found.")

if __name__ == "__main__":
    main()