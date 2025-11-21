# Job Scraper for Remote DevOps Jobs

A Playwright-based scraper to extract job listings from Remote Rocketship HTML files.

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Install Playwright browsers:
```bash
playwright install chromium
```

## Usage

1. Place your HTML file in the project directory (or update the path in `job_scraper.py`)

2. Run the scraper:
```bash
python job_scraper.py
```

3. The scraper will:
   - Extract all job listings from the HTML
   - Save data to `jobs_data.json` (JSON format)
   - Save data to `jobs_data.csv` (CSV format)

## Output Format

Each job includes:
- `index`: Job number
- `job_title`: Job title
- `company_name`: Company name
- `location`: Job location
- `date_posted`: When the job was posted
- `salary`: Salary range (if available)
- `employment_type`: Full-time, Part-time, Contract, etc.
- `seniority_level`: Junior, Mid-level, Senior, Lead, etc.
- `company_size`: Number of employees
- `description`: Job description
- `tech_stack`: Technologies/skills required (comma-separated)
- `apply_url`: Direct application URL
- `job_url`: Job listing URL
- `company_url`: Company profile URL
- `scraped_at`: Timestamp when scraped

## Webhook Integration

To send data to a webhook (e.g., Google Sheets, Zapier, Make.com, n8n):

### Option 1: Edit `job_scraper.py`

1. Uncomment the webhook section in `main()` function
2. Add your webhook URL:
```python
webhook_url = "YOUR_WEBHOOK_URL_HERE"
await scraper.send_to_webhook(webhook_url, batch_size=1)
```

### Option 2: Use the example script

1. Edit `example_with_webhook.py`
2. Add your webhook URL
3. Run: `python example_with_webhook.py`

### Webhook Payload Format

The scraper sends each job as a JSON payload. For batch mode (batch_size > 1), it sends:
```json
{
  "jobs": [job1, job2, ...]
}
```

For individual mode (batch_size = 1), it sends each job separately:
```json
{
  "index": 1,
  "job_title": "...",
  ...
}
```

## Example Webhook Payload

```json
{
  "index": 1,
  "job_title": "Senior DevOps Engineer",
  "company_name": "Flashbots",
  "location": "🌏 Anywhere in the World",
  "date_posted": "13 hours ago",
  "salary": "",
  "employment_type": "⏰ Full Time",
  "seniority_level": "🟠 Senior",
  "company_size": "11 - 50",
  "description": "Senior DevOps Engineer enhancing infrastructure...",
  "tech_stack": "Ansible, Distributed Systems, Grafana, Kubernetes, Linux, Node.js, Prometheus, Python, Rust, Terraform, Go",
  "apply_url": "https://jobs.ashbyhq.com/flashbots.net/...",
  "job_url": "https://www.remoterocketship.com/company/flashbots-net/jobs/...",
  "company_url": "https://www.remoterocketship.com/company/flashbots-net/",
  "scraped_at": "2025-01-13T10:30:00"
}
```

