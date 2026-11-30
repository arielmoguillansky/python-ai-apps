from dotenv import load_dotenv
import os
import requests
import datetime as dt

load_dotenv()

APP_ID=os.getenv('APP_ID')
API_KEY=os.getenv('API_KEY')
BASE_URL=os.getenv('BASE_URL')
SHEETY_BASE_URL=os.getenv('SHEETY_BASE_URL')
SHEETY_BEARER_TOKEN=os.getenv('SHEETY_BEARER_TOKEN')

headers = {
    "x-app-id":APP_ID,
    "x-app-key":API_KEY
}

def get_workout_stats(info):
    response = requests.post(f'{BASE_URL}/v1/nutrition/natural/exercise', headers=headers, json={
        "query": info,
    })
    return response.json()

def get_rows():
    response=requests.get(SHEETY_BASE_URL)
    print(response.json())


def add_row(workout):
    request_body = {
        "workout": {
            "date": dt.datetime.today().strftime('%d/%m/%Y'),
            "time": dt.datetime.today().strftime('%H:%M:%S'),
            "exercise": workout['exercise'],
            "duration": int(workout['duration']),
            "calories": workout['calories'],
        }
    }
    response=requests.post(SHEETY_BASE_URL, json=request_body, headers={"Authorization": f"Bearer {SHEETY_BEARER_TOKEN}"})
    print(response.json())

def main():
    user_input = ''
    while not user_input:
        user_input = input("Tell me which exercise you did: ").strip()

    stats = get_workout_stats(user_input)
    parsed_stats = {
        "exercise": stats['exercises'][0]['name'],
        "duration": stats['exercises'][0]['duration_min'],
        "calories": stats['exercises'][0]['nf_calories'],
    }
    add_row(parsed_stats)
if __name__ == "__main__":
    main()