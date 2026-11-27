from random import randint
l=list()
for i in range(15,35):
    l.append(randint(12,115))
print(l)
print(len(l))
#y-15=20 =0  > y=36
#algo de trie a bulle 
while True:
    x=False
    for i in range(0,19):
        if l[i]<mi=round(sum(l[i][1])/3,2)l[i+1]:
            """temp=l[i]
            l[i]=l[i+1]
            l[i+1]=temp"""
            l[i],l[i+1]=l[i+1],l[i]
            x=True
    if x==False:
        break

print(l)