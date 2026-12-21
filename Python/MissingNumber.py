Arr = set()

for _ in range(8):
    Arr.add(int(input("Enter Numbers : ")))
    
for i in range(1,10):
    if i not in Arr:
        print(f"{i} is not present.")

