import requests

def get_exchange_rate(currency: str) -> float:
    url = "http://localhost:4545/exchange"
    params = {'currency': currency}
    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()
        return data.get("rate")
    else:
        raise Exception(f"Ошибка запроса: {response.status_code}")

if __name__ == "__main__":
    currency = input("Введите валюту (USD/EUR): ").strip().upper()
    try:
        rate = get_exchange_rate(currency)
        print(f"Курс валюты {currency}: {rate}")
    except Exception as error:
        print(f"Ошибка: {error}")
