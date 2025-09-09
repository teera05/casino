
class User:
    def __init__(self, login, password, balance):
        self.__login = login
        self.__password = password
        self.__balance = balance
        self.__history = []

    @property
    def login(self):
        return self.__login

    @property
    def password(self):
        return self.__password

    @property
    def balance(self):
        return self.__balance

    @property
    def history(self):
        return self.__history

    @password.setter
    def password(self, password):
        if password != "":
            self.__password = password

    @balance.setter
    def balance(self, balance):
        if balance >= 0:
            self.__balance = balance

    @history.setter
    def history(self, value):
        self.__history = value

    def __str__(self):
        return f"Login - {self.__login}\tPassword - {self.__password}"



