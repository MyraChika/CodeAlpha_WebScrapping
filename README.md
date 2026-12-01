# CodeAlpha_WebScrapping
CodeAlpha Internship Task 1-Web scrapping using python,BeautifulSoup, and Pandas
Project Overview

This project was completed as part of the CodeAlpha Data Analytics Internship.

The aim of this task is to collect book information from a website using Python web scraping techniques and organise the extracted information into a structured dataset for further analysis.

Website Used

"Books to Scrape" (https://books.toscrape.com/)

Books to Scrape is a practice website designed for learning and testing web scraping techniques.

Tools and Libraries

- Python
- Requests
- BeautifulSoup
- Pandas
- Jupyter Notebook / VS Code

Data Collected

The scraping process extracts the following information:

- Title: Name of each book.
- Price: Listed price of each book.
- Rating: Star rating of each book.
- Availability: Whether the book is in stock.
- Product URL: Link to the individual book page.
- Category: Category to which the book belongs.

Project Process

1. Connected to the Books to Scrape website using Python.
2. Retrieved and parsed the website's HTML content.
3. Extracted book titles, prices, ratings and availability.
4. Collected product URLs and book categories.
5. Organised the extracted information using Pandas.
6. Saved the final dataset as a CSV file.

Project Files

- "web_scrapper.py" – Python source code used for web scraping.
- "books_dataset.csv" – Dataset containing the scraped book information.
- "requirements.txt" – Python libraries required to run the project.
- Screenshots – Visual evidence of the project and dataset.

How to Run the Project

1. Clone or download this repository.

2. Install the required libraries:
   
   "pip install -r requirements.txt"

3. Run the Python script:
   
   "python web_scrapper.py"

Output

The final output is a CSV dataset containing the extracted book information, which can be opened in Excel or used for further data analysis.

Internship

Programme: CodeAlpha Data Analytics Internship
Task: Task 1 – Web Scraping
Tools: Python, BeautifulSoup, Requests and Pandas
