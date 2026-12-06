#!/usr/bin/env python3
import sys

from urllib.request import Request, urlopen
from bs4 import BeautifulSoup


def financial(ticker, field):
    url = f'https://finance.yahoo.com/quote/{ticker}/financials/'
    request = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urlopen(request, timeout=30) as response:
        html = response.read().decode('utf-8')

    soup = BeautifulSoup(html, 'html.parser')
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
