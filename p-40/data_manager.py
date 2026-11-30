import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

SHEETY_PRICES_ENDPOINT = os.getenv("SHEETY_PRICES_ENDPOINT")
SHEETY_USERS_ENDPOINT = os.getenv("SHEETY_USERS_ENDPOINT")

class DataManager:

    def __init__(self):
        self.token = os.getenv("SHEETY_TOKEN")
        self._authorization = f'Bearer {self.token}'
        self.destination_data = {}

    def get_destination_data(self):
        response = requests.get(url=SHEETY_PRICES_ENDPOINT, headers={"Authorization": f'Bearer {self.token}'})
        data = response.json()
        self.destination_data = data["prices"]
        return self.destination_data

    # ==================== Updated the price in the spreadsheet ====================

    def update_lowest_price(self, row_id, new_price):
        new_data = {
            "price": {
                "lowestPrice": new_price
            }
        }
        requests.put(
            url=f"{SHEETY_PRICES_ENDPOINT}/{row_id}",
            json=new_data,
            headers={"Authorization": f'Bearer {self.token}'}
        )


    # ==================== Add user's info in the users spreadsheet ====================

    def add_user(self, first_name, last_name, email):
        new_data = {
            "user": {
                "firstName": first_name,
                "lastName": last_name,
                "email": email
            }
        }
        requests.post(
            url=f"{SHEETY_USERS_ENDPOINT}",
            json=new_data,
            headers={"Authorization": f'Bearer {self.token}'}
        )

    # ==================== Add user's info in the users spreadsheet ====================

    def get_customer_emails(self):
        response = requests.get(
            url=f"{SHEETY_USERS_ENDPOINT}",
            headers={"Authorization": f'Bearer {self.token}'}
        )
        users_list = response.json()
        return response.json()

