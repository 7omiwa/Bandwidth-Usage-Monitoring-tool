import csv
import os

def format_bytes(size):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0

def generate_csv(data, output_path):
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Source IP", "Username", "Sent", "Received", "Total", "Dest Count"])
        for (ip, user), stats in data:
            writer.writerow([ip, user, stats['sent'], stats['recv'], stats['total'], len(stats['destinations'])])

def generate_html(data, summary, timeframe, output_path):
    html_template = f"""
    <html>
    <head>
        <style>
            body {{ font-family: sans-serif; margin: 40px; background: #f4f7f6; }}
            .card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
            th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
            th {{ background-color: #007bff; color: white; }}
            tr:hover {{ background-color: #f1f1f1; }}
            .summary {{ display: flex; gap: 20px; margin-bottom: 20px; }}
            .stat {{ flex: 1; padding: 15px; background: #007bff; color: white; border-radius: 5px; }}
        </style>
    </head>
    <body>
        <h1>Network Usage Report</h1>
        <p>Timeframe: {timeframe}</p>
        <div class="summary">
            <div class="stat"><h3>Total Sent</h3>{format_bytes(summary['total_sent'])}</div>
            <div class="stat"><h3>Total Received</h3>{format_bytes(summary['total_recv'])}</div>
            <div class="stat"><h3>Active Users</h3>{summary['user_count']}</div>
        </div>
        <div class="card">
            <table>
                <tr><th>Source IP</th><th>Username</th><th>Sent</th><th>Received</th><th>Total</th></tr>
                {''.join([f"<tr><td>{k[0]}</td><td>{k[1]}</td><td>{format_bytes(v['sent'])}</td><td>{format_bytes(v['recv'])}</td><td><b>{format_bytes(v['total'])}</b></td></tr>" for k, v in data])}
            </table>
        </div>
    </body>
    </html>
    """
    with open(output_path, 'w') as f:
        f.write(html_template)