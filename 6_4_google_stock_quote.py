#!/usr/bin/env python3
# Python Network Programming Cookbook -- Chapter 6 (adaptado a Python 3.12)
import argparse
import yfinance as yf
from datetime import datetime

def get_quote(symbol):
    ticker = yf.Ticker(symbol)
    data = ticker.history(period="1d")
    if not data.empty:
        return data["Close"].iloc[-1]
    return f"No hay cotizacion disponible para: {symbol}"

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Busqueda de cotizacion')
    parser.add_argument('--symbol', action="store", dest="symbol", required=True)
    given_args = parser.parse_args()

    print(f"Buscando cotizacion para el simbolo '{given_args.symbol}'")
    print(f"Cotizacion de {given_args.symbol} el {datetime.today(^)}: {get_quote(given_args.symbol^)}")
