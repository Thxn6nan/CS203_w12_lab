import requests
import os

class CurrencyConversionTool:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.api_url = "https://v6.exchangerate-api.com/v6/{}/latest/".format(self.api_key)

    def convert(self, from_currency: str, to_currency: str, amount: float) -> str:
        """Convert currency from one type to another."""
        try:
            response = requests.get(f"{self.api_url}{from_currency}")
            data = response.json()
            
            if response.status_code != 200 or "conversion_rates" not in data:
                return f"Error: Unable to fetch conversion rates. Please try again later."

            conversion_rate = data["conversion_rates"].get(to_currency)
            if conversion_rate is None:
                return f"Error: Conversion rate for {to_currency} not available."

            converted_amount = amount * conversion_rate
            return f"{amount} {from_currency} = {converted_amount:.2f} {to_currency}"

        except Exception as e:
            return f"Error: {str(e)}"
