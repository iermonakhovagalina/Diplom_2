from helpers import *

class UserData:
    email='galina_galina@yandex.ru'
    password=123456
    username='Galina'
    
    credentials_with_empty_field = [
        {'email':'',
         'password':generate_password(),
         'name':generate_username()
        },
        {'email':generate_email(),
         'password': '',
         'name':generate_username()
        },
        {'email':generate_email(),
         'password':generate_password(),
         'name': ''
        }
    ]
    
class IngredientData:
    burg1=['61c0c5a71d1f82001bdaaa6d', '61c0c5a71d1f82001bdaaa72',
           '61c0c5a71d1f82001bdaaa70', '61c0c5a71d1f82001bdaaa76']
    
    burg2=['61c0c5a71d1f82001bdaaa6c', '61c0c5a71d1f82001bdaaa74',
           '61c0c5a71d1f82001bdaaa77', '61c0c5a71d1f82001bdaaa79']
    
    invalid_hash='61c0c5a71d1f82001bdaaa99'