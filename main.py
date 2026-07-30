#!/usr/bin/env python3

import requests
from bs4 import BeautifulSoup


def main():
    url = "https://books.toscrape.com/"

    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("h3")

    for book in books:
        print(book.text)


if __name__ == "__main__":
    main()