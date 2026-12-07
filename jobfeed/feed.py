"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    # Match aliases even when a job uses different capitalization.
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    # A range is open to someone with its lowest listed experience.
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        # Ignore spelling and case differences in the same listing.
        k = (j["company"].strip().lower(), j["title"].strip().lower(), normalize_city(j["city"]).lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    res = []
    for j in jobs:
        if city is not None and normalize_city(city)!=normalize_city(j["city"]):
            continue
        if role_contains is not None and role_contains.lower() not in j["title"].lower():
            continue
        if fresher_only==True and not is_fresher(j):
            continue
        res.append(j)


    # Use the same duplicate rules as the feed, then show the newest posts first.
    return sorted(dedupe(res), key=lambda job: job["posted_on"], reverse=True)
