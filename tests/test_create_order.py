import allure 
import pytest
import requests
from data import *
from urls import *

class TestCreateOrder:
    @allure.title ('Проверка ответа: создание заказа с ингредиентами авторизованным пользователем.')
    @allure.description('Тестирование запроса с разными ингредиентами для авторизованного пользователя.')
    @pytest.mark.parametrize('burger_ingredients', [IngredientData.burg1, IngredientData.burg2])
    def test_create_order_authenticated_user_success(self, create_new_user_ande_delete, burger_ingredients):
        headers = {'Authorization': create_new_user_ande_delete[1]['accessToken']}
        payload = {'ingredients': burger_ingredients}
        response = requests.post(Urls.order_create, json=payload, headers=headers)
        deserials = response.json()
        
        assert response.status_code == 200
        assert deserials['success'] is True
        assert 'name' in deserials.keys()
        assert 'number' in deserials['order'].keys()
        
    @allure.title ('Проверка создания заказа с ингредиентами неавторизованным пользователем.')
    @allure.description('Тестирование запроса с разными ингредиентами для неавторизованного пользователя.')
    @pytest.mark.parametrize('burger_ingredients', [IngredientData.burg1, IngredientData.burg2])
    def test_createorder_unauthenticated_user_success(self, burger_ingredients):
        payload={'ingredients':burger_ingredients}
        response = requests.post(Urls.order_create, json=payload, headers=Urls.headers)
        
        assert response.status_code == 200 and response.json()["success"] is True
        
    @allure.title ('Проверка создания заказа без ингредиентов авторизованным пользователем.')
    @allure.description ('Проверка создания заказа с пустым списком ингредиентов авторизованным пользователем.')
    def test_create_order_empty_ingredients_authenticated_user_with_error(self, create_new_user_ande_delete):
        headers={'Authorization':create_new_user_ande_delete[1]['accessToken']}
        payload={'ingredients':[]}
        response=requests.post(Urls.order_create, json=payload, headers=headers)

        assert response.status_code == 400  and response.json() == {'success': False,
                                                                   'message': 'Ingredient ids must be provided'}
     
    @allure.title('Проверка создания заказа с неверным хешем ингредиентов авторизованным пользователем.')
    @allure.description('Проверка создания заказа с неверным хешем ингредиентов авторизованным пользователем.')
    def test_create_order_invalid_ingredients_auth_user_with_error(self, create_new_user_ande_delete):
        headers = {'Authorization': create_new_user_ande_delete[1]['accessToken']}
        payload = {'ingredients': [IngredientData.invalid_hash]}
        response = requests.post(Urls.order_create, json=payload, headers=headers)
        assert response.status_code in (400, 500)
        try:
            body = response.json()
        except ValueError:
            body = {}
        if body:
            assert body.get('success') is False

