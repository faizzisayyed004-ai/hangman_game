import csv
import os
from datetime import datetime

PRICE_FILE = "sp500_prices.csv"
SUMMARY_FILE = "portfolio_summary.csv"


def load_prices():
    prices = {}
    if os.path.exists(PRICE_FILE):
        with open(PRICE_FILE, newline="") as f:
            for row in csv.DictReader(f):
                prices[row["ticker"].strip().upper()] = float(row["price"])
    return prices


def live_price(ticker):
    try:
        import yfinance as yf
        return float(yf.Ticker(ticker).history(period="1d")["Close"].iloc[-1])
    except Exception:
        return None


def get_price(ticker, prices):
    if ticker in prices:
        return prices[ticker]
    p = live_price(ticker)
    if p is not None:
        return p
    return float(input(f"  {ticker} ka current price manually daalo: "))


def add_positions():
    portfolio = {}
    print("Stocks daalo. Khatam karne ke liye ticker khaali chhodo (Enter).")
    while True:
        ticker = input("Ticker (e.g. AAPL): ").strip().upper()
        if not ticker:
            break
        try:
            buy = float(input("  Buy price: "))
            qty = float(input("  Shares quantity: "))
        except ValueError:
            print("  Galat number, dobara try karo.")
            continue
        portfolio[ticker] = {"buy_price": buy, "qty": qty}
    return portfolio


def analyse(portfolio, prices):
    rows = []
    for ticker, pos in portfolio.items():
        current = get_price(ticker, prices)
        invested = pos["buy_price"] * pos["qty"]
        value = current * pos["qty"]
        pct = (value - invested) / invested * 100 if invested else 0
        rows.append({
            "ticker": ticker,
            "qty": pos["qty"],
            "buy_price": round(pos["buy_price"], 2),
            "current_price": round(current, 2),
            "invested": round(invested, 2),
            "market_value": round(value, 2),
            "gain_loss_pct": round(pct, 2),
        })
    return rows


def print_report(rows):
    print("\n" + "=" * 78)
    print(f"{'Ticker':<8}{'Qty':>8}{'Buy':>10}{'Now':>10}{'Invested':>12}{'Value':>12}{'P/L %':>9}")
    print("-" * 78)
    for r in rows:
        print(f"{r['ticker']:<8}{r['qty']:>8}{r['buy_price']:>10}{r['current_price']:>10}"
              f"{r['invested']:>12}{r['market_value']:>12}{r['gain_loss_pct']:>8}%")
    total_inv = sum(r["invested"] for r in rows)
    total_val = sum(r["market_value"] for r in rows)
    total_pct = (total_val - total_inv) / total_inv * 100 if total_inv else 0
    print("-" * 78)
    print(f"Total invested: {total_inv:.2f} | Portfolio value: {total_val:.2f} | P/L: {total_pct:.2f}%")
    print("=" * 78)
    return total_inv, total_val, total_pct


def save_summary(rows, total_inv, total_val, total_pct):
    fields = ["timestamp"] + list(rows[0].keys())
    new_file = not os.path.exists(SUMMARY_FILE)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(SUMMARY_FILE, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new_file:
            w.writeheader()
        for r in rows:
            w.writerow({"timestamp": ts, **r})
        w.writerow({"timestamp": ts, "ticker": "TOTAL", "invested": round(total_inv, 2),
                    "market_value": round(total_val, 2), "gain_loss_pct": round(total_pct, 2)})
    print(f"Summary '{SUMMARY_FILE}' me save ho gayi.")


def main():
    portfolio = add_positions()
    if not portfolio:
        print("Koi stock nahi daala.")
        return
    rows = analyse(portfolio, load_prices())
    totals = print_report(rows)
    save_summary(rows, *totals)


if __name__ == "__main__":
    main()