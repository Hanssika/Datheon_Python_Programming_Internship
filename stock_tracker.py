"""Task 2: Stock Portfolio Performance Tracker."""
import csv
import math
import os
from datetime import datetime

FILE = "portfolio_log.csv"


def ask_number(prompt):
    """Keep asking until the user types a number above zero."""
    while True:
        try:
            value = float(input(prompt))
            if value > 0 and math.isfinite(value):
                return value
        except ValueError:
            pass
        print("Enter a number greater than 0.")


def analyse(ticker, buy, current, qty):
    return {
        "ticker": ticker,
        "quantity": qty,
        "buy_price": buy,
        "current_price": current,
        "value": round(current * qty, 2),
        "gain_loss_percent": round((current - buy) / buy * 100, 2),
    }


def save(holdings):
    new_file = not os.path.exists(FILE)
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["time", *holdings[0]])
        if new_file:
            writer.writeheader()
        for h in holdings:
            writer.writerow({"time": time, **h})


def main():
    holdings = []
    while True:
        ticker = input("Stock ticker (or 'done'): ").strip().upper()
        if ticker == "DONE":
            break
        if not ticker:
            continue
        buy = ask_number("Buy price: ")
        current = ask_number("Current price: ")
        qty = ask_number("Quantity: ")
        holdings.append(analyse(ticker, buy, current, qty))

    if not holdings:
        print("No stocks entered.")
        return

    for h in holdings:
        print(f"{h['ticker']}: value {h['value']:.2f}, "
              f"gain/loss {h['gain_loss_percent']:+.2f}%")
    print(f"Total portfolio value: {sum(h['value'] for h in holdings):.2f}")
    save(holdings)
    print("Saved to", FILE)


if __name__ == "__main__":
    main()
