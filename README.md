# Web Scraper Django Project

## About
This beginner-friendly project uses Python, Django, Requests, BeautifulSoup, HTML and CSS. It collects book information from the public practice website https://books.toscrape.com/.

## Fields collected
- Book title
- Price
- Rating
- Book URL
- Availability

## Pagination
The scraper starts from page 1, reads the books, finds the website's Next link and opens the next page. The user can choose between 1 and 10 pages. A one-second delay is added between page requests.

## Responsible scraping
Before requesting each page, the program checks the website's robots.txt using Python's RobotFileParser. It uses a clear User-Agent, a request timeout and handles HTTP/network errors. If robots.txt does not allow a page, scraping stops with an error.

## Setup
Open this folder in VS Code terminal and run:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser. Select the number of pages and click Start Scraping. Click Download CSV to save the results.

## CSV
The downloaded file is named `scraped_books.csv`. It contains one row per book and the five fields listed above. Missing values are written as `Not available`.

## Notes
This is a local educational project. The scraper makes requests from the computer running Django. Do not use it to access private pages or ignore a website's robots.txt rules.
