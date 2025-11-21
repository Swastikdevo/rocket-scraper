"""
Job Scraper using Playwright
Scrapes job listings from Remote Rocketship HTML file
"""

import asyncio
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict
from playwright.async_api import async_playwright
import aiohttp


class JobScraper:
    def __init__(self, html_file_path: str):
        self.html_file_path = Path(html_file_path)
        self.jobs: List[Dict] = []
        
    async def scrape_jobs(self) -> List[Dict]:
        """Main method to scrape jobs from HTML file"""
        async with async_playwright() as p:
            # Launch browser in headless mode
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            
            # Load the HTML file
            file_url = f"file://{self.html_file_path.absolute()}"
            await page.goto(file_url, wait_until="networkidle")
            
            # Wait for content to load
            await page.wait_for_timeout(2000)
            
            # Use evaluate to extract all job data at once to avoid element handle issues
            jobs_data = await page.evaluate("""
                () => {
                    const jobCards = document.querySelectorAll('div[role="button"][tabindex="0"]');
                    const jobs = [];
                    
                    jobCards.forEach((card, index) => {
                        try {
                            const job = {};
                            
                            // Job Title
                            const titleElem = card.querySelector('h3 a');
                            job.job_title = titleElem ? titleElem.innerText.trim() : '';
                            job.job_url = titleElem ? titleElem.href : '';
                            
                            // Company Name
                            const companyElem = card.querySelector('h4 a');
                            job.company_name = companyElem ? companyElem.innerText.trim() : '';
                            job.company_url = companyElem ? companyElem.href : '';
                            
                            // Date Posted
                            const allPs = Array.from(card.querySelectorAll('p'));
                            job.date_posted = '';
                            for (const p of allPs.slice(0, 3)) {
                                const text = p.innerText;
                                if (text && (text.toLowerCase().includes('ago') || 
                                    text.toLowerCase().includes('yesterday') ||
                                    ['January', 'February', 'March', 'April', 'May', 'June',
                                     'July', 'August', 'September', 'October', 'November', 'December']
                                    .some(month => text.includes(month)))) {
                                    job.date_posted = text.trim();
                                    break;
                                }
                            }
                            
                            // Company Size
                            job.company_size = '';
                            const sizeDivs = Array.from(card.querySelectorAll('div[tabindex="0"]'));
                            for (const div of sizeDivs) {
                                const p = div.querySelector('p');
                                if (p) {
                                    const text = p.innerText;
                                    if (text && /\\d/.test(text) && (text.includes('-') || text.includes(','))) {
                                        if (!text.toLowerCase().includes('employees') && 
                                            !text.includes('₹') && !text.includes('$')) {
                                            job.company_size = text.trim();
                                            break;
                                        }
                                    }
                                }
                            }
                            
                            // Description
                            job.description = '';
                            for (const p of allPs) {
                                const text = p.innerText;
                                if (text && text.length > 80) {
                                    const lower = text.toLowerCase();
                                    if (!lower.includes('ago') && !lower.includes('yesterday') && 
                                        !lower.includes('hours') && !lower.includes('days') &&
                                        !text.includes('₹') && !text.includes('$') && 
                                        !lower.includes('employees')) {
                                        job.description = text.trim();
                                        break;
                                    }
                                }
                            }
                            
                            // Location
                            const locationElem = card.querySelector('a[href*="/country/"] p');
                            job.location = locationElem ? locationElem.innerText.trim() : '';
                            
                            // Salary
                            job.salary = '';
                            for (const div of sizeDivs) {
                                const p = div.querySelector('p');
                                if (p) {
                                    const text = p.innerText;
                                    if (text && (text.includes('₹') || text.includes('$') || 
                                        text.toUpperCase().includes('USD') || text.includes('💵'))) {
                                        job.salary = text.trim();
                                        break;
                                    }
                                }
                            }
                            
                            // Employment Type
                            const empTypeElem = card.querySelector('a[href*="/jobs/full-time"] p, a[href*="/jobs/part-time"] p, a[href*="/jobs/contract"] p');
                            job.employment_type = empTypeElem ? empTypeElem.innerText.trim() : '';
                            
                            // Seniority Level
                            job.seniority_level = '';
                            const seniorityElems = Array.from(card.querySelectorAll('a[href*="/jobs/"] p'));
                            for (const elem of seniorityElems) {
                                const text = elem.innerText;
                                if (text && (text.includes('🟢') || text.includes('🟡') || 
                                    text.includes('🟠') || text.includes('🔴') || text.includes('⚪️') ||
                                    text.includes('Junior') || text.includes('Mid-level') || 
                                    text.includes('Senior') || text.includes('Lead') || 
                                    text.includes('Entry'))) {
                                    job.seniority_level = text.trim();
                                    break;
                                }
                            }
                            
                            // Tech Stack
                            const techStack = [];
                            for (const div of sizeDivs) {
                                const p = div.querySelector('p');
                                if (p) {
                                    const text = p.innerText.trim();
                                    if (text && text.length < 40 && text.length > 1) {
                                        if (!text.includes('₹') && !text.includes('$') && 
                                            !text.toLowerCase().includes('ago') && 
                                            !text.toLowerCase().includes('yesterday') &&
                                            !text.toLowerCase().includes('hours') &&
                                            !text.toLowerCase().includes('days') &&
                                            !text.toLowerCase().includes('employees') &&
                                            !text.includes('💵') && !text.includes('💰') &&
                                            !text.includes('⏰') && !text.includes('🟢') &&
                                            !text.includes('🟡') && !text.includes('🟠') &&
                                            !text.includes('🔴') && !text.includes('⚪️')) {
                                            if (/^[A-Za-z0-9\\s\\.\\-\\+]+$/.test(text)) {
                                                if (!techStack.includes(text) && 
                                                    text !== 'Full Time' && text !== 'Part Time' && 
                                                    text !== 'Contract') {
                                                    techStack.push(text);
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                            job.tech_stack = techStack.join(', ');
                            
                            // Apply URL
                            job.apply_url = '';
                            const allLinks = Array.from(card.querySelectorAll('a'));
                            for (const link of allLinks) {
                                if (link.innerText && link.innerText.includes('Apply')) {
                                    if (link.href && !link.href.startsWith('#')) {
                                        job.apply_url = link.href;
                                        break;
                                    }
                                }
                            }
                            
                            // View Job URL
                            job.view_job_url = job.job_url;
                            for (const link of allLinks) {
                                if (link.innerText && link.innerText.includes('View Job')) {
                                    if (link.href) {
                                        job.view_job_url = link.href;
                                        break;
                                    }
                                }
                            }
                            
                            job.index = index + 1;
                            jobs.push(job);
                        } catch (e) {
                            console.error('Error extracting job:', e);
                        }
                    });
                    
                    return jobs;
                }
            """)
            
            print(f"Found {len(jobs_data)} job listings")
            
            # Process the extracted data
            for job_data in jobs_data:
                try:
                    # Add scraped_at timestamp
                    job_data['scraped_at'] = datetime.now().isoformat()
                    # Use view_job_url as job_url if available
                    if 'view_job_url' in job_data:
                        job_data['job_url'] = job_data['view_job_url']
                        del job_data['view_job_url']
                    
                    self.jobs.append(job_data)
                    print(f"✓ Scraped job {job_data.get('index', '?')}: {job_data.get('job_title', 'N/A')}")
                except Exception as e:
                    print(f"✗ Error processing job: {str(e)}")
                    continue
            
            await browser.close()
            return self.jobs
    
    
    def save_to_json(self, output_file: str = 'jobs_data.json'):
        """Save scraped jobs to JSON file"""
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(self.jobs, f, indent=2, ensure_ascii=False)
        print(f"\n✓ Saved {len(self.jobs)} jobs to {output_file}")
    
    
    async def send_to_webhook(self, webhook_url: str, send_all_at_once: bool = True):
        """Send scraped jobs to webhook (for n8n, Google Sheets, or other services)
        
        Args:
            webhook_url: The webhook URL to send data to
            send_all_at_once: If True, send all jobs in one request. If False, send individually.
        """
        if not self.jobs:
            print("No jobs to send")
            return
        
        print(f"\nSending {len(self.jobs)} jobs to webhook...")
        print(f"Webhook URL: {webhook_url}\n")
        
        async with aiohttp.ClientSession() as session:
            if send_all_at_once:
                # Send all jobs in one request
                try:
                    await self._post_jobs_payload(
                        session=session,
                        webhook_url=webhook_url,
                        jobs_payload=self.jobs,
                        execution_mode='production',
                        timeout=120
                    )
                except Exception as e:
                    print(f"✗ Error sending jobs: {str(e)}")
                    import traceback
                    traceback.print_exc()
            else:
                # Send jobs individually (same format, single-item array)
                success_count = 0
                failed_count = 0
                
                for idx, job in enumerate(self.jobs, 1):
                    try:
                        await self._post_jobs_payload(
                            session=session,
                            webhook_url=webhook_url,
                            jobs_payload=[job],
                            execution_mode='production',
                            timeout=30
                        )
                        success_count += 1
                        print(f"✓ [{success_count}/{len(self.jobs)}] Sent: {job.get('job_title', 'N/A')} at {job.get('company_name', 'N/A')}")
                    except Exception as e:
                        failed_count += 1
                        print(f"✗ [{idx}/{len(self.jobs)}] Error: {str(e)}")
                
                print(f"\n{'=' * 60}")
                print(f"Webhook Summary: {success_count} successful, {failed_count} failed")
                print(f"{'=' * 60}")
    
    def _format_job_for_webhook(self, job: Dict) -> Dict:
        """Format job data for webhook in a clean, structured format"""
        return {
            'index': job.get('index', ''),
            'job_title': job.get('job_title', '').strip(),
            'company_name': job.get('company_name', '').strip(),
            'location': job.get('location', '').strip(),
            'date_posted': job.get('date_posted', '').strip(),
            'salary': job.get('salary', '').strip(),
            'employment_type': job.get('employment_type', '').strip(),
            'seniority_level': job.get('seniority_level', '').strip(),
            'company_size': job.get('company_size', '').strip(),
            'description': job.get('description', '').strip(),
            'tech_stack': job.get('tech_stack', '').strip(),
            'apply_url': job.get('apply_url', '').strip(),
            'job_url': job.get('job_url', '').strip(),
            'company_url': job.get('company_url', '').strip(),
            'scraped_at': job.get('scraped_at', '')
        }

    async def _post_jobs_payload(self, session, webhook_url: str, jobs_payload: List[Dict], execution_mode: str, timeout: int = 60):
        """Helper to post jobs array in consistent n8n format"""
        formatted_jobs = [self._format_job_for_webhook(job) for job in jobs_payload]
        payload = {
            'body': {
                'jobs': formatted_jobs,
                'total_count': len(formatted_jobs),
                'scraped_at': datetime.now().isoformat()
            },
            'webhookUrl': webhook_url,
            'executionMode': execution_mode
        }
        
        async with session.post(
            webhook_url,
            json=payload,
            timeout=aiohttp.ClientTimeout(total=timeout),
            headers={'Content-Type': 'application/json'}
        ) as response:
            if response.status not in [200, 201, 204]:
                error_text = await response.text()
                raise RuntimeError(f"Status {response.status}: {error_text[:200]}")


async def main():
    """Main function to run the scraper"""
    html_file = "Remote DevOps Jobs in India – Apply Now_cleaned.html"
    webhook_url = "https://n8n.cloudastra.co/webhook/aae47a54-cda7-47bb-8747-25ff76b90f9e"
    
    if not Path(html_file).exists():
        print(f"Error: File '{html_file}' not found!")
        return
    
    print("=" * 60)
    print("Remote DevOps Jobs Scraper")
    print("=" * 60)
    print(f"Loading HTML file: {html_file}\n")
    
    scraper = JobScraper(html_file)
    
    # Scrape jobs
    jobs = await scraper.scrape_jobs()
    
    if jobs:
        print(f"\n{'=' * 60}")
        print(f"✓ Successfully scraped {len(jobs)} jobs")
        print(f"{'=' * 60}\n")
        
        # Save to JSON (for backup/reference)
        scraper.save_to_json('jobs_data.json')
        
        # Send to webhook (all jobs in one request)
        print(f"\nSending all data to webhook in one request...")
        await scraper.send_to_webhook(webhook_url, send_all_at_once=True)
        
        print(f"\n{'=' * 60}")
        print("Scraping and webhook sending completed successfully!")
        print(f"{'=' * 60}")
    else:
        print("\n✗ No jobs found!")


if __name__ == "__main__":
    asyncio.run(main())

