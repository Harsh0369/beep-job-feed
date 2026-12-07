# Notes
- `min_years` used `nums[-1]`, the last number found in the text. So `0-2 yrs` came out as 2.
- `Bangalore` missed the city alias, and the same post could survive deduping with different casing or city names.
- I lowercased city input, used the smallest year found, and normalized cities in the duplicate check.
- `search()` now handles optional city and title filters, removes duplicates, and sorts by `posted_on` (newest first).
- I added `GET /jobs` with Python's built-in HTTP server to return the search results as JSON.
- I chose the backend track and deployed the API on Render: https://beep-job-feed-dqy0.onrender.com/jobs
- `min_years` still assumes numbers mean years; it would misread `2 months`. The supplied data has no month-based experience, so I left that out.
- The three supplied tests pass. I also tried a filtered `/jobs` request and checked that an unknown path returns 404.
