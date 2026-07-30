
# Python Web Scraping

## Overview

This project demonstrates the fundamentals of web scraping using Python. It uses the `requests` library to retrieve a webpage and `BeautifulSoup` to parse the HTML and extract information.

The current version connects to the Books to Scrape practice website and extracts data from the page.

## Features

- Connects to a website using HTTP requests
- Parses HTML using BeautifulSoup
- Extracts page information
- Demonstrates basic web scraping techniques

## Technologies Used

- Python 3
- Requests
- BeautifulSoup4

## Project Structure

```
WebScrabbing/
│── .venv/
│── .gitignore
│── README.md
│── requirements.txt
└── main.py
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

## Future Improvements

- Extract book titles
- Extract prices
- Extract ratings
- Save data to a CSV file
- Scrape multiple pages

## Author

**Teboho Mothibi**

Bachelor of Information Technology Student

Learning Python, Web Scraping, APIs, and Software Development.
