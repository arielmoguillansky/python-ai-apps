import requests
from dotenv import load_dotenv
import os
import twilio.rest as twilio
import json

load_dotenv()

api_key = os.getenv("TWILIO_API_KEY")
api_secret = os.getenv("TWILIO_API_SECRET")
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
client = twilio.Client(api_key, api_secret, account_sid)

message = client.messages.create(
    from_="+17372508034",
    to="+541130871992",
    body="sms_2fa"
)

print(message.body)

nasa_endpoint = 'https://science.nasa.gov/wp-json/wp/v2/apod-basic'
api_key = 'GKmRbqRtdqmLN9HHbG8jwHTPgWWKRgd9dTLLtNN7'

def fetch_nasa_picture():
   data = requests.get(nasa_endpoint, params={'api_key': api_key})
   print(list(data.json()[0].keys()))
   data.raise_for_status()
   return data.json()[0]['url']













def main():
   image = fetch_nasa_picture()
   print(image)

if __name__ == '__main__':
    main()
