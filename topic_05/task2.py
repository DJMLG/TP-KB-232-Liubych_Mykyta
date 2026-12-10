import requests

url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"

def getRate(currency):
    response = requests.get(url)
    for item in response.json():
        if item["cc"] == currency:
            return item["rate"]
    return None

currency = input("Enter currency (EUR, USD, PLN): ").upper()
if currency in ["EUR", "USD", "PLN"]:
    amount = float(input("Enter amount: "))
    rate = getRate(currency)
    print("Rate:", rate)
    print(amount, currency, "=", round(amount * rate, 2), "UAH")
else:
    print("Wrong currency")
