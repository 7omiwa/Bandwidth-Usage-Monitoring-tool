def process_traffic(logs, limit=10):
    aggregated = {}

    for log in logs:
        source_ip = log.get("Source IP")
        if not source_ip: continue
            
        username = log.get("Username") or "not shown"
        sent = int(log.get("Sent Bytes", 0) or 0)
        recv = int(log.get("Received Bytes", 0) or 0)
        
        key = (source_ip, username)
        if key not in aggregated:
            aggregated[key] = {"sent": 0, "recv": 0, "total": 0, "destinations": set()}
            
        aggregated[key]["sent"] += sent
        aggregated[key]["recv"] += recv
        aggregated[key]["total"] += (sent + recv)
        aggregated[key]["destinations"].add(log.get("Destination IP", "Unknown"))

    # Sort and slice
    sorted_data = sorted(aggregated.items(), key=lambda x: x[1]["total"], reverse=True)
    top_consumers = sorted_data[:limit]
    
    # Calculate global stats
    summary = {
        "total_sent": sum(d['sent'] for k, d in aggregated.items()),
        "total_recv": sum(d['recv'] for k, d in aggregated.items()),
        "user_count": len(aggregated)
    }
    
    return top_consumers, summary