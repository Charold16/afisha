from dotenv import load_dotenv
import os

def print_info():
	load_dotenv()
	host = os.getenv('host')
	database = os.getenv('database')
	port = os.getenv('port')    
	authentification = os.getenv('authentification')
	user = os.getenv('user')
	password = os.getenv('password')
	print(f"База данных: {database}/n Порт: {port}/n Аутентификация: {authentification}/n Пользователь: {user}/n Пароль: {password}/n Хост: {host}/n ")
print_info()
