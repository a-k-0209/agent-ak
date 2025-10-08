import yfinance
from pydantic import BaseModel, Field
from langchain.tools import StructuredTool

class StockDataInput(BaseModel):
    ticker: str = Field(description="The ticker symbols of the stock")
    period: str = Field(description="The period or time frame of the stock data")
    interval: str = Field(description="The interval of the stock data")
    # data: list[dict] = Field(description="The data of the stock in a list of dictionaries")

class fetch_stock_data(StructuredTool):
    name: str = "fetch_stock_data"
    description: str = "Fetch the stock data for the given ticker symbol"
    args_schema: type[BaseModel] = StockDataInput

    def _run(self, ticker: str, period: str = "3mo", interval: str = "1d"):
        try:
            # stock = yfinance.Ticker(ticker)
            # hist = stock.history(period=period, interval=interval)
            # result = hist.reset_index().to_dict(orient="records")
            # return result
            print(f"Fetching stock data for {ticker} with period {period} and interval {interval}")
            return "Stock data fetched successfully"
        except Exception as e:
            return f"Error fetching stock data: {e}"
