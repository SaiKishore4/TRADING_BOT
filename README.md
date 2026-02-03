# Binance Futures Testnet Trading Bot (Python)

## Overview
A simple CLI-based trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Features
- MARKET and LIMIT orders
- BUY / SELL support
- Input validation
- Logging of requests & responses
- Structured, reusable code

## Setup
1. Create a virtual environment (optional)
   python -m venv venv
   source venv/bin/activate  (Windows: venv\Scripts\activate)

2. Install dependencies
   pip install -r requirements.txt

3. Set environment variables
   export BINANCE_API_KEY=your_key
   export BINANCE_API_SECRET=your_secret

## Run Examples
### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000

## Assumptions
- Uses Binance Futures USDT-M Testnet
- No leverage configuration (default)

## Logs
Logs are stored in bot.log