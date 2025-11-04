import pytest
import requests
from urls import *
from data import *

@pytest.fixture
def create_new_user_ande_delete():
    payload_cred = {
        'email': generate_email(),
        'password': generate_password(),
        'name': generate_username()
    }
    response = requests.post(Urls.user_create, json=payload_cred)
    response_body = response.json()

    yield payload_cred, response_body

    access_token = response_body.get('accessToken')
    if access_token:
        requests.delete(Urls.user_delete, headers={'Authorization': access_token})

@pytest.fixture
def create_user_and_order_and_delete(create_new_user_ande_delete):
    access_token = create_new_user_ande_delete[1].get('accessToken')
    headers = {'Authorization': access_token} if access_token else {}
    payload = {'ingredients': IngredientData.burg2}
    response_body = requests.post(Urls.order_create, json=payload, headers=headers)

    yield access_token, response_body

    if access_token:
        requests.delete(Urls.user_delete, headers={'Authorization': access_token})
