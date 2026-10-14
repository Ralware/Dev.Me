def Fibonacci(N):
    
    FibSeries = []
    
    for Num in range(N):
        if Num == 0:
            FibSeries.append(0)
        elif Num == 1:
            FibSeries.append(1)
        else:
            FibSeries.append(FibSeries[Num-2]+FibSeries[Num-1])        
    
    return FibSeries

print(Fibonacci(10))            
             
        