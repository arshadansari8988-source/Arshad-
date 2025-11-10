'''a=list(input("enter the number"))
b=int(a[-1])+int(a[-2])
print(b) '''


data=input().split('a') # split method is used to split the string into a list where each word is a list item
print (data)

'''ZIP FUNCTION'''
d1=['a','c']
d2=[1,2]
new=dict(zip(d1,d2))
print(new)
print(type(new))