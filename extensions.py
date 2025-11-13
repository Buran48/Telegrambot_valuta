import requests

class APIException(Exception):
    pass

class Valuta:
    @staticmethod
    def get_price(base, quote, amount):
        url = f"https://api.exchangerate.host/convert?from={base}&to={quote}&amount={amount}"
        otvet = requests.get(url)
        dannye = otvet.json()
        return dannye["result"]
