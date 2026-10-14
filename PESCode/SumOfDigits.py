def SumDigits(Num):
    
    Sum = 0
    
    for Digit in str(Num):
        Sum += int(Digit)
    
    return Sum    

print(SumDigits(123))