#def can be optimized but idgaf
import random
lowerBound = int(input("What is the lower bound for your number? "))
upperBound = int(input("What is the upper bound for your number? "))
num = random.randint(lowerBound,upperBound);
if ((num%2)==0):
  if (num==lowerBound):
    num += 1
    print(num)
  elif (num==upperBound):
    num -= 1
    print(num)
  else: 
    if (random.randint(0,1)==0):
      num -= 1
      print(num)
    else:
      num +=1
      print(num)
else:
 print(num)
