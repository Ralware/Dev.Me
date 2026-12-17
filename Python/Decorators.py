def func_decorator(func):
    
    def inner_func():
        print("inner func initializing...")
        func()
        print("inner func terminating...")
    
    return inner_func

@func_decorator
def func_hello():
    print("func_hello initiated")

func_hello()
