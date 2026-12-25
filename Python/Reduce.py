from functools import reduce

num = "1729"


sum = reduce(lambda s,n : s + int(n),num,0)

print(sum)
