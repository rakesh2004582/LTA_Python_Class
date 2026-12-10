

def cheking(role):
    def decorator(fun):
        def wrapper(*args,**kwd):
            res=fun(*args,**kwd)
            return f"{res} | by the {role}"
        return wrapper      
    return decorator

@cheking("Admin")
def login(username,password):
    if not username=="admin":
        raise Exception("user not found !")
    else:
        if not password=="abc123":
            raise Exception("Password not match !")
        else:
            return "User login ...."
# decorator=login   decorator confirming like this 
# wrapper("username","pass")  wrapper will have the actual call the real funtion 
try:
    print(login("admin","abc123"))
except Exception as e:
    print(e)