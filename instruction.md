Analyze the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

Success criteria:
1. `/app/report.json` exists and contains a JSON object with exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is the number of non-empty log lines in `/app/access.log`.
3. `unique_ips` is the number of distinct client IP addresses, using the first whitespace-separated field on each non-empty log line.
4. `top_path` is the request path with the highest request count, parsed from the quoted HTTP request line.

You have 120 seconds.
