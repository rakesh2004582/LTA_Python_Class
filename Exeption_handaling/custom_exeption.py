
class UserNotFount(Exception):
    def __init__(self, msg):
        super().__init__(msg)


def login(username):
    if username!="sfsdfsdf":
        raise UserNotFount("user not found")

try:
    login("jvghchfx")
except UserNotFount as e:
    print(e)