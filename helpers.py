import random
import string

# Генерация почты
def generate_email():
    return f"artyomkarpets39{random.randint(100, 999)}@ya.ru"

# Генерация случайного пароля
def generate_password(length=8):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

# Генерация случаного имени пользователя
def generate_name():
    return f"Brooo{random.randint(000, 999)}"