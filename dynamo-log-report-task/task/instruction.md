# Log Analysis Task

You are given an Apache-style access log at `/app/access.log`.

Your task is to write a Python script that reads this log and produces a JSON summary report.

## Requirements

1. Read the file `/app/access.log`
2. Compute the following statistics:
   - **total_requests**: The total number of valid HTTP requests in the log
   - **unique_ips**: The number of unique client IP addresses
   - **top_path**: The most frequently requested URL path

3. Write the results to `/app/report.json` in this exact format:
```json
{
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html"
}