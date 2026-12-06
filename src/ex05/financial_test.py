#!/usr/bin/env python3
import sys
import time

import requests
from bs4 import BeautifulSoup
import pytest
from unittest.mock import Mock, patch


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


@pytest.fixture
def revenue_result():
    response = Mock(text='<div class="row"><div class="column">Total Revenue</div>'
                         '<div class="column">100,000</div></div>')
    with patch.object(requests, 'get', return_value=response), patch.object(time, 'sleep'):
        return financial('MSFT', 'Total Revenue')


def test_total_revenue(revenue_result):
    assert revenue_result == ('Total Revenue', '100,000')


def test_returns_tuple(revenue_result):
    assert isinstance(revenue_result, tuple)


def test_invalid_ticker():
    response = Mock()
    response.raise_for_status.side_effect = requests.HTTPError('404 Not Found')
    with patch.object(requests, 'get', return_value=response), patch.object(time, 'sleep'):
        with pytest.raises(requests.HTTPError):
            financial('INVALID_TICKER', 'Total Revenue')


if __name__ == '__main__':
    try:
        print(financial(*sys.argv[1:]))
    except Exception as error:
        print(f'Error: {error}', file=sys.stderr)
        sys.exit(1)
