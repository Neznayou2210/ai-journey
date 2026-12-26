import requests

# Отправляем GET-запрос
response = requests.get("https://api.exchangerate-api.com/v4/latest/USD")

# Проверяем, что запрос успешен (код 200)
print("Статус:", response.status_code)

# Получаем данные в формате JSON и превращаем в словарь Python
data = response.json()

# Смотрим, что внутри
print("Базовая валюта:", data["base"])
print("Курс рубля:", data["rates"]["RUB"])
print("Курс евро:", data["rates"]["EUR"])