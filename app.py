
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

def main():
    tickers = [
        "PTTEP", "TISCO", "KKP", "KTC", "TCAP",
        "BCP", "SPRC", "BLA", "RCL", "AMATA",
        "SAWAD", "SPALI", "WHAUP", "SIRI", "AP",
        "AEONTS", "BAM", "PRM", "QH", "GFPT"
    ]

    # Change this to the date you want to test
    target_date = "2026-12-09"

    start = datetime.strptime(target_date, "%Y-%m-%d")
    end = start + timedelta(days=1)

    results = []

    for ticker in tickers:

        symbol = ticker + ".BK"

        try:
            data = yf.Ticker(symbol).history(
                start=start,
                end=end,
                interval="1d",
                auto_adjust=False,
                actions=False
            )

            if not data.empty and "Close" in data.columns:

                close = data["Close"].dropna()

                if not close.empty:
                    price = float(close.iloc[-1])

                    results.append({
                        "Ticker": ticker,
                        "Date": target_date,
                        "Close": price,
                        "Status": "OK"
                    })
                    continue

            results.append({
                "Ticker": ticker,
                "Date": target_date,
                "Close": None,
                "Status": "NO DATA"
            })

        except Exception as e:

            results.append({
                "Ticker": ticker,
                "Date": target_date,
                "Close": None,
                "Status": f"ERROR: {str(e)}"
            })

    df = pd.DataFrame(results)

    print(df.to_string(index=False))

    df.to_csv("yfinance_test.csv", index=False)

    print("\nSuccessful:", (df["Status"] == "OK").sum())
    print("Missing/errors:", (df["Status"] != "OK").sum())

if __name__ == "__main__":
    main()
    print("\nDone.")
