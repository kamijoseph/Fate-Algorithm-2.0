
# stock prices
import yfinance as yf
import pandas as pd

#fetch stock prices
def get_stock_prices(ticker, start, end):
    try:
        
        stock_data = yf.download(ticker, start=start, end=end)
        if stock_data.empty:
            print(f"no data found for {ticker} from {start} to {end}")
            return None
        print("succesfuly downloaded {ticker} from {start} to {end} as specified")
        print("stocks data:\n", stock_data.head())
        return stock_data

    except Exception as e:
        print("an error occured while fetching the {ticker} price: ", e)
        return None

# cleaner function
def clean_stock_data(stock_data):
    stock_data = stock_data.reset_index()
    stock_data = stock_data.drop(0)
    stock_data = stock_data.drop("Date", axis=1)
    stock_data = stock_data.drop("Price", axis=1)