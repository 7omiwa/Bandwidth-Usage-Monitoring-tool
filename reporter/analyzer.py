def process_traffic(logs, limit=10):
    # This dictionary will store unique users as keys
    # Key format: (IP, Username)
    aggregated = {}

    for log in logs:
        source_ip = log.get("Source IP")
        # Handle cases where "Username" might be missing/None
        username = log.get("Username") or "Anonymous"
        
        if not source_ip: 
            continue
            
        sent = int(log.get("Sent Bytes", 0) or 0)
        recv = int(log.get("Received Bytes", 0) or 0)
        
        # Create a unique identifier for this user
        group_key = (source_ip, username)
        
        if group_key not in aggregated:
            # Initialize a new unique user entry
            aggregated[group_key] = {
                "sent": 0, 
                "recv": 0, 
                "total": 0, 
                "destinations": set()
            }
            
        # AGGREGATION: Add the new log's data to the existing totals for this user
        aggregated[group_key]["sent"] += sent
        aggregated[group_key]["recv"] += recv
        aggregated[group_key]["total"] += (sent + recv)
        
        dest_ip = log.get("Destination IP")
        if dest_ip:
            aggregated[group_key]["destinations"].add(dest_ip)

    # Sort the unique users by their TOTAL consumption
    sorted_data = sorted(
        aggregated.items(), 
        key=lambda x: x[1]["total"], 
        reverse=True
    )
    
# Slice the data first
    top_consumers = sorted_data[:limit]
    
    summary = {
        "total_sent": sum(d['sent'] for d in aggregated.values()),
        "total_recv": sum(d['recv'] for d in aggregated.values()),
        # CHANGE THIS LINE:
        "user_count": len(top_consumers) 
    }
    
    return top_consumers, summary