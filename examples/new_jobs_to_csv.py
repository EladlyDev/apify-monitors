"""Company career pages -> CSV: append jobs posted since the last run.

Works with Greenhouse, Lever, Ashby, Workday, Workable, SmartRecruiters, Recruitee, Teamtailor and Breezy boards.

Env: APIFY_TOKEN
"""
import csv
import os

from apify_run import run

jobs = run('eladlydev/career-site-jobs-monitor', {
    'companies': ['https://jobs.ashbyhq.com/openai', 'https://boards.greenhouse.io/airbnb'],
    'titleKeywords': ['engineer'],
    'monitorMode': 'new',
    'maxJobsPerCompany': 100,
    'includeDescription': False,
    'monitorName': 'my-job-watch',
})

FIELDS = ['company', 'title', 'location', 'department', 'postedAt', 'url']
new_file = not os.path.exists('jobs.csv')
with open('jobs.csv', 'a', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction='ignore')
    if new_file:
        w.writeheader()
    w.writerows(jobs)
print(f'added {len(jobs)} new jobs to jobs.csv')
