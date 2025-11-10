a=int (input("enter three digit"))
b=a%10
c=a//100
swap=b*100+c*1+(a//10)%10*10
print(swap)
