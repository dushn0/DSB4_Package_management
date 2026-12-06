#!/usr/bin/env python3
import sys
import time

import requests
from bs4 import BeautifulSoup


def financial(ticker, field):
    time.sleep(5)
    url = f'https://finance.yahoo.com/quote/{ticker}/financials/'
    response = requests.get(
        url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')
    for row in soup.select('div.row'):
        cells = row.select('div.column')
        values = [cell.get_text(' ', strip=True) for cell in cells]
        if values and values[0] == field:
            return tuple(values)

    raise ValueError(f'Field {field!r} not found for {ticker!r}')


if __name__ == '__main__':
    try:
        print(financial(*sys.argv[1:]))
    except Exception as error:
        print(f'Error: {error}', file=sys.stderr)
        sys.exit(1)
