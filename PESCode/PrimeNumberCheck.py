def PrimeNumberCheck(Num):
    
    for Div in range(1,Num+1):
        
        if Num % Div == 0 and Div != Num:
            return False
        
    return True    

print(PrimeNumberCheck(6))