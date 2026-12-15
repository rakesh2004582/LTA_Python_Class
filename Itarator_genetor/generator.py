# import time
import sys  
# def countdown(n):
#     time.sleep(2)
#     yield n
#     time.sleep(2)
#     yield n-1
#     time.sleep(2)
#     yield n-2

# for i in countdown(5):
#     print(i)

# it = countdown(5)

# print(next(it))




com=[n*n for n in range(1_000_000)]
gen=(n*n for n in range(1_000_000))

print(sys.getsizeof(com))
print(sys.getsizeof(gen))


