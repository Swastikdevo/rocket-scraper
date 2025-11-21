#!/bin/bash
# Test webhook with curl command

TEST_WEBHOOK_URL="https://n8n.cloudastra.co/webhook-test/aae47a54-cda7-47bb-8747-25ff76b90f9e"

# Sample payload
PAYLOAD='{
  "jobs": [
    {
      "index": 1,
      "job_title": "Senior DevOps Engineer",
      "company_name": "Test Company",
      "location": "🌏 Remote",
      "date_posted": "1 day ago",
      "salary": "₹2M - ₹2.5M / year",
      "employment_type": "⏰ Full Time",
      "seniority_level": "🟠 Senior",
      "company_size": "51 - 200",
      "description": "This is a test job description for testing the webhook integration.",
      "tech_stack": "Kubernetes, Docker, AWS, Terraform, Python",
      "apply_url": "https://example.com/apply/1",
      "job_url": "https://example.com/job/1",
      "company_url": "https://example.com/company/test",
      "scraped_at": "2025-01-13T10:30:00"
    }
  ],
  "total_count": 1,
  "scraped_at": "2025-01-13T10:30:00",
  "test_mode": true
}'

echo "Testing webhook: $TEST_WEBHOOK_URL"
echo ""
echo "Sending payload..."
echo ""

curl -X POST "$TEST_WEBHOOK_URL" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD" \
  -w "\n\nHTTP Status: %{http_code}\n"


