import requests
import json
import os
from datetime import datetime

# Target a clean, open developer job API
URL = "https://remotive.com/api/remote-jobs?limit=5"

def fetch_jobs():
    print(f"[{datetime.now()}] Fetching latest developer roles...")
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        jobs = data.get("jobs", [])
        output_file = "latest_jobs.md"
        
        with open(output_file, "w") as f:
            f.write(f"# Latest Remote Developer Jobs — Generated {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
            for job in jobs:
                f.write(f"### [{job.get('title')}]({job.get('url')})\n")
                f.write(f"- **Company:** {job.get('company_name')}\n")
                f.write(f"- **Category:** {job.get('category')}\n")
                f.write(f"- **Published:** {job.get('publication_date')[:10]}\n\n")
        
        print(f"✓ Success! Saved 5 jobs to {os.path.abspath(output_file)}")
        
    except Exception as e:
        print(f"✗ Error running scraper: {e}")

if __name__ == "__main__":
    fetch_jobs()
