def Factorial(Num):
    
    Fact = 1
    
    for N in range(1,Num+1):
        Fact *= N
        
    return Fact

print(Factorial(5))    