import subprocess
import random
import json

def get_token():
    command = [
        r"C:\Program Files\TrueConf Server\tc_regkey.exe",
        "get",
        "Configuration",
        "Status Security"
    ]

    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        output = result.stdout
        return output.strip()
    
    except subprocess.CalledProcessError as e:
        print(f"Ошибка выполнения: {e.stderr}")
        return None

def create_user(token, server_name, index):
    url = f"https://{server_name}/api/v3.11/users?access_token={token}"
    loader = {
        "id":f"User_{index}",
        "login_name":f"User_{index}",
        "password":f"User!361{random.randint(500,1000)}",
        "email":f"User_{index}@gmail.com"
        }
    json_loader = json.dumps(loader)
    command = [
       "curl", 
       "-k", 
       "--proxy-insecure",
       "-X",
       "POST",
       url,
       "-H", "Content-Type: application/json",
       "-d", json_loader
    ]
    print(f"Пытаюсь подключиться к: {url}")
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        print(loader)
        with open('user_info.txt', 'a') as user_info:
            user_info.write(f"{loader}\n")
        print(f"Ответ сервера:{result.stdout}")
        return f"User_{index}"
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при создании user_{index}: {e.stderr}")
        return None


def create_conf(server_name, conf_type, token, users_list,conference_name,server_owner):
    conf_id = random.randint(10500,20500)
    invitations_list = [{"id": f"{uid}@{server_name}"} for uid in users_list]
    loader = {
        "id":conf_id,
        "type":conf_type,
        "topic":conference_name,
        "owner":server_owner,
        "max_podiums": 16,
        "schedule":{
            "type":-1
        },
        "invitations":invitations_list
        }
    json_loader = json.dumps(loader)
    url = f"https://{server_name}/api/v3.11/conferences?access_token={token}"
    command = [
       "curl", "-g", "-X", "POST",
       f'"{url}"',
       "-H", "Content-Type: application/json",
       "-d", json_loader
    ]
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        print(loader)
        with open('server_info.txt', 'a') as server_info:
            server_info.write(f"{loader}\n")
        print(f"Ответ сервера:{result.stdout}")
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при создании conference_{conf_id}: {e.stderr}")
        return None

def launcher(server_name,server_owner):
    token = get_token()
    if not token:
        return "Не удалось получить токен"
    with open('conferences.json', 'r', encoding='utf-8') as f:
        config = json.load(f)
    for conf_name, info in config.items():
        users_list = []
        user_count = info['users']
        for _ in range(int(user_count)):
            user_index = random.randint(69502,70000)
            users_list.append(create_user(token,server_name,user_index))
        create_conf(server_name,info["type"],token,users_list,conf_name,server_owner)
    return("Конференции запущены, юзеры приглашены")

server_name = input("Введите название сервера: ")
server_owner = input("Введите владельца сервера в формате :")
try:
    launcher(server_name,server_owner)
except Exception as e:
    print(f"ошибка: {e}")
