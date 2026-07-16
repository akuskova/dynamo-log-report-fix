There is an access log at /app/access.log. Parse it and write a summary report to
/app/report.json as a JSON object with these fields:

- "total_requests": the total number of log lines (requests) in the file
- "unique_ips": the number of distinct client IP addresses that appear
- "top_path": the request path (e.g. "/index.html") requested most often

Success criteria:
1. /app/report.json exists and contains valid JSON.
2. total_requests equals the number of log lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in the log.
4. top_path equals the most frequently requested path in the log.
