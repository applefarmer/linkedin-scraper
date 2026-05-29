import requests
from bs4 import BeautifulSoup
import random
import time
import re
from datetime import datetime
import os
import csv
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage

headers = {'User-Agent': ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
                          'AppleWebKit/537.36 (KHTML, like Gecko) '
                          'Chrome/145.0.0.0 Safari/537.36')}
os.makedirs('jobs', exist_ok=True)
def create_old_list():
    old = [] # Stores previously seen job IDs to avoid duplicates
    old_txt = os.path.exists('old.txt')
    if old_txt:
        with open('old.txt', 'r') as f:
            for line in f:
                old.append(line.strip())
    return old
def get_soup(session, url):
    r = session.get(url, headers=headers)
    soup = BeautifulSoup(r.text, 'lxml')
    return soup
def get_page(soup, old):
    page_jobs = []
    page_tags = soup.select('li')
    if not page_tags:
        return None
    for page_tag in page_tags:
        link = page_tag.select_one('a.base-card__full-link')['href']
        job_id = re.search(r'(\d+)\?', link).group(1)
        if job_id in old:
            continue
        job = {'job_id': job_id,
               'title': page_tag.select_one('h3').text.strip(),
               'age': page_tag.select_one('time').text.strip(),
               'company': page_tag.select_one('a.hidden-nested-link').text.strip(),
               'location': page_tag.select_one('span.job-search-card__location').text.strip(),
               'job_link': 'https://www.linkedin.com/jobs/view/' + job_id,
               'company_link': page_tag.select_one('a.hidden-nested-link')['href']}
        page_jobs.append(job)
    return page_jobs
def get_pages(session, old):
    start = 0
    jobs = []
    while True:
        url = ('https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search'
               f'?keywords=Python%20Developer&location=Saudi%20Arabia&start={start}')
        soup = get_soup(session, url)
        time.sleep(random.uniform(2, 5))
        page_jobs = get_page(soup, old)
        if page_jobs is None:
            print('No more pages.')
            break
        print(f'Got page {int((start / 10) + 1)}.')
        jobs.extend(page_jobs)
        start += 10
    print(f'Found {len(jobs)} new jobs.')
    return jobs
def create_old_text(jobs):
    with open('old.txt', 'a') as f:
        for job in jobs:
            f.write(job['job_id'] + '\n')
    print('Saved jobs to old.txt.')
def save_to_csv(jobs, now):
    filepath = os.path.join('jobs', f'{now}.csv')
    with open(filepath, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, jobs[0].keys())
        w.writeheader()
        w.writerows(jobs)
    print('Saved jobs to CSV.')
def sendmail(now):
    load_dotenv()
    sender = os.getenv('sender')
    receiver = os.getenv('receiver')
    password = os.getenv('password')
    host = os.getenv('host')
    msg = EmailMessage()
    msg['From'] = sender
    msg['To'] = receiver
    msg['Subject'] = 'New Jobs'
    msg.set_content('Attached CSV file.')
    filename = f'{now}.csv'
    filepath = os.path.join('jobs', filename)
    with open(filepath, 'rb') as f:
        jobs = f.read()
    msg.add_attachment(jobs, filename=filename, maintype='text', subtype='csv')
    with smtplib.SMTP(host, 587) as s:
        s.starttls()
        s.login(sender, password)
        s.send_message(msg)
    print('Sent jobs by email.')
def main():
    old = create_old_list()
    with requests.session() as session:
        jobs = get_pages(session, old)
    if jobs:
        create_old_text(jobs)
        now = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        save_to_csv(jobs, now)
        sendmail(now)
if __name__ == '__main__':
    main()