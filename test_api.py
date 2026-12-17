
import requests

url = "http://127.0.0.1:5000/predict"

sample_news = {
    "news": """
    The government announced a new economic program
    designed to support local businesses and create jobs.
    Officials stated that the program will begin next month.
    """
}

response = requests.post(url, json=sample_news)

print("Status Code:", response.status_code)
print("Prediction Result:")
print(response.json())
