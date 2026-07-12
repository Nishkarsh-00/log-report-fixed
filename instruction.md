Analyze the Apache access log located at /app/access.log.

Create a JSON report at /app/report.json.

Success criteria:

1. The report is valid JSON.
2. Include a field named "total_requests" containing the total number of log entries.
3. Include a field named "unique_ips" containing the number of distinct client IP addresses.
4. Include a field named "top_path" containing the most frequently requested request path.
5. Save the report to /app/report.json.