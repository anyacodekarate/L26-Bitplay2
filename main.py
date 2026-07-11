a, b = 8, 7

print('=== Odd Hunt ===')
print('a ^ a =', a ^ a)      
print('a ^ 0 =', a ^ 0)       
print('Equal (XOR):', (a ^ b) == 0) 

arr=[3,5,3,5,9]
result=0
for i in arr:result^= i
print("ODD OCCURING ITEM IS=",result)

nums=[4,2,7,4,2,7,9]
result=0
for i in nums: result^=i
print("ODD OCURRING RESULT IS = ",result)

pair=[3,9,3,5,5,7]
xab=0
for n in pair: xab^=n
print("XOR of 2 odds:",xab,"->",bin(xab))

setbit=xab&-xab
x,y=0,0
for n in pair:
    if n & setbit: x^=n
    else: y^=n
print("Two odd_occuring",x,"and",y)

