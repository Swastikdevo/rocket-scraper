# Quick Start Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
playwright install chromium
```

## Step 2: Run the Scraper

```bash
python job_scraper.py
```

This will:
- Scrape all jobs from the HTML file
- Save to `jobs_data.json` and `jobs_data.csv`

## Step 3: Set Up Webhook (Optional)

### For Google Sheets:

1. Create a Google Apps Script webhook:
   - Go to Google Sheets
   - Extensions → Apps Script
   - Create a function to receive POST data
   - Deploy as a web app
   - Copy the webhook URL

2. Update `job_scraper.py`:
```python
webhook_url = "https://script.google.com/macros/s/YOUR_SCRIPT_ID/exec"
await scraper.send_to_webhook(webhook_url, batch_size=1)
```

### For Zapier/Make.com:

1. Create a webhook trigger
2. Copy the webhook URL
3. Update the script with your URL

### For n8n:

1. Create a webhook node
2. Copy the webhook URL
3. Update the script with your URL

## Output Files

- `jobs_data.json` - All jobs in JSON format
- `jobs_data.csv` - All jobs in CSV format (easy to import to Excel/Sheets)

## Troubleshooting

**Issue: No jobs found**
- Check that the HTML file path is correct
- Ensure the HTML file contains job listings

**Issue: Webhook not working**
- Verify the webhook URL is correct
- Check webhook service is accepting POST requests
- Ensure JSON payload format matches webhook expectations

**Issue: Playwright errors**
- Run: `playwright install chromium`
- Check Python version (3.7+ required)


