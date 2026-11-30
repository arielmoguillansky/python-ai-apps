import datetime as dt
import os

import requests
from dotenv import load_dotenv


load_dotenv()

pixela_endpoint=os.getenv("PIXELA_ENDPOINT")
token=os.getenv("PIXELA_TOKEN")
pixela_create_user = f'{pixela_endpoint}/users'
username = 'ariel92'
graphid = 'ariel92graph1'
#https://pixe.la/v1/users/ariel92/graphs/ariel92graph1.html


def create_user():
    user_params = {'token':token ,'username': username, 'agreeTermsOfService': 'yes', 'notMinor': 'yes'}
    response = requests.post(pixela_create_user, json=user_params)
    print(response.json())


def create_graph():
    user_params = {'id': graphid ,'name': 'My first graph', 'unit': 'Km', 'type': 'float', 'color': 'momiji'}
    response = requests.post(f'{pixela_create_user}/{username}/graphs', json=user_params, headers={'X-USER-TOKEN': token})
    print(response.json())

def add_graph():
    user_params = {'date': dt.datetime.now().strftime("%Y%m%d"), 'quantity': '4'}
    response = requests.post(f'{pixela_create_user}/{username}/graphs/{graphid}', json=user_params,
                             headers={'X-USER-TOKEN': token})
    print(response.json())


def edit_graph():
    user_params = { 'quantity': '10'}
    updated_date = dt.datetime.now().strftime("%Y%m%d")
    response = requests.put(f'{pixela_create_user}/{username}/graphs/{graphid}/{updated_date}', json=user_params,
                             headers={'X-USER-TOKEN': token})
    print(response.json())

def delete_graph():
    user_params = {'quantity': '10'}
    deleted_date = dt.datetime.now().strftime("%Y%m%d")
    response = requests.delete(f'{pixela_create_user}/{username}/graphs/{graphid}/{deleted_date}', json=user_params,
                            headers={'X-USER-TOKEN': token})
    print(response.json())

#create_user()
#create_graph()
edit_graph()