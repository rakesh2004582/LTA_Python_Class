

def outer(fun):
 
    def inner():
        res=fun()
        return res+" please wait .. ragistration in under way to process .."
    return inner


@outer
def ragistration():
    return "ragistration starting ..."



print(ragistration())
