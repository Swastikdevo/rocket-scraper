@echo off
REM Test webhook with curl using actual data format

curl -X POST "https://n8n.cloudastra.co/webhook-test/aae47a54-cda7-47bb-8747-25ff76b90f9e" ^
  -H "Content-Type: application/json" ^
  -d "{\"body\":{\"jobs\":[{\"index\":8,\"job_title\":\"DevOps Engineer\",\"company_name\":\"Prescient Security\",\"location\":\"🇮🇳 India – Remote\",\"date_posted\":\"4 days ago\",\"salary\":\"\",\"employment_type\":\"⏰ Full Time\",\"seniority_level\":\"🟢 Junior\",\"company_size\":\"51 - 200\",\"description\":\"DevOps Engineer developing and maintaining CI/CD pipelines and cloud infrastructure for security solutions. Collaborating with developers for smooth deployments and high reliability.\",\"tech_stack\":\"Ansible, AWS, Azure, Cloud, Docker, Google Cloud Platform, Grafana, JavaScript, Jenkins, Kubernetes, Linux, Node.js, Prometheus, Python, React, Terraform\",\"apply_url\":\"https://prescientsecurity.bamboohr.com/careers/55\",\"job_url\":\"https://www.remoterocketship.com/company/prescientsecurity/jobs/devops-engineer-india-remote/\",\"company_url\":\"https://www.remoterocketship.com/company/prescientsecurity/\",\"scraped_at\":\"2025-11-14T15:13:14.579388\"}],\"total_count\":1,\"scraped_at\":\"2025-11-14T15:13:14.579388\"},\"webhookUrl\":\"https://n8n.cloudastra.co/webhook-test/aae47a54-cda7-47bb-8747-25ff76b90f9e\",\"executionMode\":\"test\"}"

echo.
echo Done!

