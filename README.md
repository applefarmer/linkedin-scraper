# LinkedIn Scraper
A Python script that scrapes job listings (specifically Python Developer role in Saudi Arabia) from LinkedIn

---
## What it Does
- Scrapes multiple pages from LinkedIn guest API endpoint
- Extracts: Job ID, Job title, Posting age, Company name, Company location, Job link, Company link
- Avoids duplicate jobs using `old.txt`
- Saves new jobs into a timestamped CSV file inside `jobs/`
- Sends the CSV file via email
- Updates `old.txt` with seen job IDs

---
## Project Structure
```
.  
│── linkedin_scraper.py      # Main scraper script  
│── .env                     # Environment variables  
│── requirements.txt         # Python dependencies  
└── README.md                # Project documentation
```
---
## Generated Files
```
.  
│── old.txt                  # Stored IDs of previously seen job listings  
└── jobs/                    # New jobs Saved into timestamped CSV files
```

---
## Setup
### 1. Install Dependencies:
```bash
pip install -r requirements.txt
```
### 2. Create .env File:
```.env
sender=your_email@example.com
receiver=receiver_email@example.com
password=your_email_password
host=smtp.gmail.com
```
Notes:  
You may need an App Password instead of your normal password

---
## Run
```bash
python linkedin_scraper.py
```

---
## Example Console Output
```
Got page 1.
Got page 2.
Got page 3.
No more pages.
Found 12 new jobs.
Saved jobs to old.txt.
Saved jobs to CSV.
Sent jobs by email.
```

---
## Disclaimer
This project is intended for educational and personal use only  
Use responsibly and avoid excessive or abusive requests
