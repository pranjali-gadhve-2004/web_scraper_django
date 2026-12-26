import csv
import io

from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render

from .scraper import scrape_books, save_to_csv

def home(request):
    rows = []
    if request.method == "POST":
        try:
            pages = int(request.POST.get("pages", "2"))
            pages = max(1, min(pages, 10))
            rows = scrape_books(max_pages=pages, delay=1.0)
            save_to_csv(rows, "scraped_books.csv")
            request.session["scraped_rows"] = rows
            messages.success(request, f"Successfully collected {len(rows)} books from up to {pages} pages.")
        except Exception as error:
            messages.error(request, str(error))
    else:
        rows = request.session.get("scraped_rows", [])
    return render(request, "scraper/home.html", {"rows": rows, "count": len(rows)})

def download_csv(request):
    rows = request.session.get("scraped_rows", [])
    output = io.StringIO()
    columns = ["title", "price", "rating", "url", "availability"]
    writer = csv.DictWriter(output, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)
    response = HttpResponse(output.getvalue(), content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="scraped_books.csv"'
    return response
