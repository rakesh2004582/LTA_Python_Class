from functools import wraps

def check(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        # print("value come from the args  : ",args)
        # print("value come from the kwargs : ",kwargs)
        # case:1 - if args are not 2 
        if not len(args)==2:
            raise Exception("Invalid number of arguments !")
        # case 2: if username less then 4 
        if len(args[0])<4:
            raise Exception("Username must be grater then 4 character !")
        #case 3: if password less then 6
        if len(args[1])<6:
            raise Exception("Password must be grather then 6 charcter ! ")

        for i in range(3):
            res= func(*args,**kwargs)
            if res==None:
                print(f"Attempt {i+1} failed !")
            else:
                return f"{res} | by the decorator"
            
        raise Exception("All attempts failed!")
    return wrapper




@check
def login(username,password):
    print("login initiated ....")
    if not username=="admin":
        raise Exception("user not found !")
    else:
        if not password=="abc123":
            raise Exception("Password not match !")
        else:
            return "User login ...."

username=input("Enter username : ")
password=input("Enter password : ")
try:
    print(login(username,password))
    print(login.__name__)
except Exception as e:
    print(e)