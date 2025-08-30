i=1
while i<=10:
    if i !=5:
        print(i)
    i+=1
odd=[]
even=[]
num=1
while num <= 20:
    if num %2==0:
        even.append(num)
    else:
        odd.append(num)
    num+=1
print(even)
print(odd)


x=0
ic10=True
ic5=False
ic15=False

while x <=100:
    if ic10:
        x+=10
        print(x)
        ic10=c15=False
        ic5=True
        if ic5:
            x+=5
            print(x)
            ic10=ic5=False
            ic15=True
            if ic15:
                x+=15
                print(x)
                
                ic5=c15=False
                ic10=True



incre10=True
y=0
while y <100:
    if incre10:
        y+=10
        print(y)
        incre10=False
       
    else:
        y+=5
        print(y)
        icre10=True
       
shouldincrementBy10 =True
z=0
while z<100:
    if shouldincrementBy10:
        z+=10
        print(z)
        shouldincrementBy10=False
    else:
        z+=5
        print(z)
        shouldincrementBy10=True


