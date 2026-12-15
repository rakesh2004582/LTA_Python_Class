
# list=[3,4,45,6,7,7,5]
# # for i in list:
# #     print(i)
# itr=iter(list)
# print(next(itr))
# print(next(itr))

# list1=["this is","a","list"]
 
list=list(range(1,10))
print(type(list))

it=iter(list)

while True:
    try:
        print(next(it))
    except Exception as e:
        print(e)
        break

