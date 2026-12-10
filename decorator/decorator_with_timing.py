
def timing(time):
    def decoraotr(fun):
        # pass
        def wrapper():
            for i in range(time):
                fun()
        return wrapper
        
    return decoraotr




@timing(3)
def run():
    print("running  ....")

run()