import requests
import urllib3

# Suppress SSL warnings if using self-signed certs (common in local net devices)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def fetch_logs(api_url, token, start_ms, end_ms):
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    payload = {
        "query": "TYPE = traffic",
        "from": start_ms,
        "to": end_ms
    }

    all_hits = []
    while True:
        try:
            response = requests.post(api_url, headers=headers, json=payload, verify=False)
            response.raise_for_status()
            data = response.json()
            
            hits = data.get("results", {}).get("hits", [])
            if not hits:
                break
            
            all_hits.extend(hits)
            
            cursor = data.get("cursor")
            if not cursor:
                break
            payload = {"cursor": cursor}
            
        except requests.exceptions.RequestException as e:
            print(f"[!] API Error: {e}")
            break
            
    return all_hits