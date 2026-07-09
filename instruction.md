An Apache-style access log is at `/app/access.log`. Parse every non-empty line and write a JSON summary report to `/app/report.json`.

The report must be a JSON object with exactly these keys:
- `total_requests` (integer): number of log lines processed
- `unique_ips` (integer): count of distinct client IP addresses (first field on each line)
- `top_path` (string): the request path that appears most often; break ties by choosing the lexicographically smallest path

Success criteria:
1. `/app/report.json` exists and contains valid JSON with keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IPs in the log.
4. `top_path` equals the most frequent request path in the log (lexicographically smallest on ties).
