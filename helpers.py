from faker import Faker

fake = Faker()
fakeRu=Faker(locale='ru_RU')

def generate_email():
    email=fake.free_email()
    return email

def generate_password():
    password=fake.password(length=10, special_chars=True, digits=True, upper_case=True,lower_case=True)
    return password 

def generate_username():
    username=fakeRu.first_name()
    return username
