There is an Apache access log at /app/access.log. Parse it and write a
JSON summary to /app/report.json with the following fields:

1. /app/report.json must exist and contain valid JSON.
2. total_requests  – total number of log entries
3. unique_ips      – number of distinct client IP addresses
4. top_path        – the URL path that appears most often
