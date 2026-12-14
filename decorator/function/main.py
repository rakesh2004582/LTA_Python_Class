# def add():
#     print("hi")

 

# # def main():
# #     add()

# # if __name__=="__main__":
# #     main()
# # else:
# #     print("error")

# print(add.__name__)
import functools
import time
def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result=23
        return result
    return wrapper

@log_calls
def add(a, b):
    time.sleep(3)
    return a + b

add(3, 4)
print(add.__name__)   

@log_calls
def sub(a,b):
    return a-b
    
sub(9,8)
print(sub.__name__)