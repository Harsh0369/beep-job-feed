# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

Live API: https://beep-job-feed-dqy0.onrender.com/jobs
Example: https://beep-job-feed-dqy0.onrender.com/jobs?city=Pune&q=analyst

Run the tests: `python -m pytest -q`.

Run the API: `python app.py`, then open `http://localhost:8000/jobs?city=Pune&q=analyst`.
The `city` and `q` filters are optional. Responses are fresher-only JSON, newest first.
The server uses Python's standard library, so it needs no additional runtime packages.
