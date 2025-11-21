"""
Test script to send sample data to test webhook
Does not affect production webhook
"""

import asyncio
import aiohttp
from datetime import datetime
import json


async def test_webhook():
    """Test the webhook with sample data"""
    
    # Test webhook URL
    test_webhook_url = "https://n8n.cloudastra.co/webhook-test/aae47a54-cda7-47bb-8747-25ff76b90f9e"
    
    # Test job data (using actual format from production)
    test_job = {
        "index": 8,
        "job_title": "DevOps Engineer",
        "company_name": "Prescient Security",
        "location": "🇮🇳 India – Remote",
        "date_posted": "4 days ago",
        "salary": "",
        "employment_type": "⏰ Full Time",
        "seniority_level": "🟢 Junior",
        "company_size": "51 - 200",
        "description": "DevOps Engineer developing and maintaining CI/CD pipelines and cloud infrastructure for security solutions. Collaborating with developers for smooth deployments and high reliability.",
        "tech_stack": "Ansible, AWS, Azure, Cloud, Docker, Google Cloud Platform, Grafana, JavaScript, Jenkins, Kubernetes, Linux, Node.js, Prometheus, Python, React, Terraform",
        "apply_url": "https://prescientsecurity.bamboohr.com/careers/55",
        "job_url": "https://www.remoterocketship.com/company/prescientsecurity/jobs/devops-engineer-india-remote/",
        "company_url": "https://www.remoterocketship.com/company/prescientsecurity/",
        "scraped_at": datetime.now().isoformat()
    }
    
    # Create list of jobs (append more entries here to test arrays)
    test_jobs = [test_job]
    
    # Create payload in n8n format (matches production structure)
    payload = {
        "body": {
            "jobs": test_jobs,
            "total_count": len(test_jobs),
            "scraped_at": datetime.now().isoformat()
        },
        "webhookUrl": test_webhook_url,
        "executionMode": "test"
    }
    
    print("=" * 60)
    print("Testing Webhook")
    print("=" * 60)
    print(f"Test Webhook URL: {test_webhook_url}")
    print(f"Sending {len(test_jobs)} test job(s) in array format...\n")
    
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                test_webhook_url,
                json=payload,
                timeout=aiohttp.ClientTimeout(total=30),
                headers={'Content-Type': 'application/json'}
            ) as response:
                print(f"Status Code: {response.status}")
                
                response_text = await response.text()
                
                if response.status in [200, 201, 204]:
                    print("✓ Webhook test successful!")
                    if response_text:
                        print(f"\nResponse: {response_text[:500]}")
                else:
                    print(f"✗ Webhook test failed!")
                    print(f"Error: {response_text[:500]}")
                
                print("\n" + "=" * 60)
                print("Payload sent:")
                print("=" * 60)
                print(json.dumps(payload, indent=2, ensure_ascii=False))
                
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(test_webhook())


