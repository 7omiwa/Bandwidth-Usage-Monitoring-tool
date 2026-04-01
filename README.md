# Network Usage Reporter

A modular Python-based tool designed to scrape traffic logs from the Fortinet/ManageEngine RestAPI, aggregate bandwidth consumption by user, and generate professional HTML and CSV reports.

### Key Features
*   **Real-time Tracking**: Monitor live download and upload speeds.
*   **Usage History**: View daily and monthly data consumption summaries.
*   **Alert Notifications**: (Optional: mention if you have data limit alerts).
*   **User-Friendly Interface**: Clean display of network statistics.

---

## 📸 Screenshots
<img width="545" height="177" alt="image" src="https://github.com/user-attachments/assets/d335fc37-d449-45d2-9fb5-1ce601f535a4" />

<img width="1893" height="590" alt="image" src="https://github.com/user-attachments/assets/46209dca-8e3f-4dc8-b3a4-8761adba9091" />

---

## Project Structure
The project is organized into distinct layers to separate data collection, processing, and visualization:
Plaintext

```
network-usage-reporter/
│── main.py            # Entry point: Orchestrates fetch, analysis, and formatting
│── requirements.txt   # Project dependencies
│── reporter/
│   ├── fetcher.py     # API communication (Requests)
│   ├── analyzer.py    # Data processing & aggregation logic
│   └── formatter.py   # Report generation (HTML/CSV)
└── output/            # Generated reports (Report_TopN_Timestamp.html)
```

## Getting Started



### 1 Prerequisites
Ensure you have Python 3.x installed. It is recommended to use a virtual environment.
```Bash
# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
# Install dependencies
pip install -r requirements.txt
```

### 2 Configuration
Open **main.py** and update the following variables with your network details:
```
API_URL: The endpoint for your RestAPI.
TOKEN: Your Bearer Authorization token.
```

### 3. Running the Reporter

Run the script from the root directory using the following syntax:

Default Run (Top 10 users, last 30 minutes):
```Bash
python main.py
```
Custom Run:
```Bash
# Get the top 20 users for the last 2 hours (120 minutes)
python main.py --top 20 --minutes 120
```
<img width="829" height="83" alt="image" src="https://github.com/user-attachments/assets/e128fcc1-af14-4c86-be7c-728d85ce2214" />


## Features

 fetcher.py: 
   - Handles API pagination using cursors and manages secure/insecure SSL connections.
     
 analyzer.py:
   - Aggregates data by Source IP and Username.
   - Calculates total Sent and Received bytes.
   - Compiles a unique list of Destination IPs per user.
     
  formatter.py:
   - CSV Report: Perfect for Excel data crunching.
   - HTML Dashboard: A clean, responsive UI with summary cards for total network throughput and user activity.


## Troubleshooting
 No data found: Ensure your TOKEN is valid and that there has been active traffic on the firewall during the --minutes window specified.
 
 SSL Warnings: The script is configured to ignore insecure SSL warnings (verify=False), which is common for internal network appliances. Use caution on public networks.
