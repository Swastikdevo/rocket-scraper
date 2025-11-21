"""
Configuration file for Job Scraper
Copy this file to config.py and update with your settings
"""

# HTML file to scrape
HTML_FILE = "Remote DevOps Jobs in India – Apply Now_cleaned.html"

# Webhook configuration (for Google Sheets, Zapier, Make.com, etc.)
WEBHOOK_URL = ""  # Add your webhook URL here
WEBHOOK_BATCH_SIZE = 1  # Number of jobs to send per request (1 = individual, >1 = batch)

# Output files
OUTPUT_JSON = "jobs_data.json"
OUTPUT_CSV = "jobs_data.csv"

# Enable/disable features
SAVE_TO_JSON = True
SAVE_TO_CSV = True
SEND_TO_WEBHOOK = False  # Set to True when webhook URL is configured


