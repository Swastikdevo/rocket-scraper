"""
Example script showing how to use the scraper with webhook integration
"""

import asyncio
from job_scraper import JobScraper
from pathlib import Path


async def main():
    """Example: Scrape jobs and send to webhook"""
    
    # Configuration
    html_file = "Remote DevOps Jobs in India – Apply Now_cleaned.html"
    webhook_url = "YOUR_WEBHOOK_URL_HERE"  # Replace with your actual webhook URL
    
    if not Path(html_file).exists():
        print(f"Error: File '{html_file}' not found!")
        return
    
    print("Starting job scraper with webhook...")
    scraper = JobScraper(html_file)
    
    # Scrape jobs
    jobs = await scraper.scrape_jobs()
    
    if jobs:
        print(f"\n✓ Successfully scraped {len(jobs)} jobs")
        
        # Save to files
        scraper.save_to_json('jobs_data.json')
        scraper.save_to_csv('jobs_data.csv')
        
        # Send to webhook
        if webhook_url and webhook_url != "YOUR_WEBHOOK_URL_HERE":
            await scraper.send_to_webhook(webhook_url, batch_size=1)
        else:
            print("\n⚠ Webhook URL not configured. Skipping webhook send.")
    else:
        print("No jobs found!")


if __name__ == "__main__":
    asyncio.run(main())


