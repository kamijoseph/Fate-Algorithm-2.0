
# stock prices
import yfinance as yf
import pandas as pd
import os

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
def clean_stock_data(stock_data: pd.DataFrame) -> pd.DataFrame:

    try:
        cleaned_data = stock_data.copy()
        cleaned_data = cleaned_data.columns.get_level_values(0)
        cleaned_data.columns.name = None
        cleaned_data = cleaned_data.drop("Date", axis=1)
        cleaned_data = cleaned_data.drop("Price", axis=1)
        cleaned_data["Date"] = pd.to_datetime(cleaned_data["Date"])
        print("succesfully cleaned the data")
        return cleaned_data
    
    except Exception as e:
        print("error encountered during cleaning:\n", e)
        return None
    
# save data into a csv
def save_data(ticker, cleaned_data, start, end):

    try:
        data_dir = "../data"
        os.makedirs(data_dir, exist_ok=True)
        file_name = f"/{data_dir}/{ticker}_prices_{start}_to_{end}.csv"
        cleaned_data.to_csv(file_name)
        print(f"data saved succesfully at {file_name}")
    except Exception as e:
        print("error encountered during saving of the data:\n", e)
    
# show basic infor about the data
def view_basic_information(cleaned_data: pd.DataFrame):
    print("*****== basic data information ==*****\n\n")

    # shape
    print("***== shape ==***\n")
    print(cleaned_data.shape)

    # head
    print("***== top five ==***\n")
    print(cleaned_data.head())

    # tail
    print("***== last five ==***")
    print(cleaned_data.tail())

    # basic data information
    print("***== data info ==***\n")
    print(cleaned_data.info())

    # brief statistical description
    print("***== stats ==***")
    print(cleaned_data.describe())

# main function
def main():
    pass

if __name__ == "__main__":
    main()
