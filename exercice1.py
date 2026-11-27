res = {"Ahmed": [12, 14, 16],"Sara": [17, 18, 15], "Youssef": [8, 10, 9],"Salma": [14, 16, 13]}
#Question1
for k in res:
    #calculer la moyenne de chaque etudiant 
    s=0 
    for x in res[k]:
        s=s+x 
    moy=round(s/len(res[k]),2)
    print(f"la moyenne de {k} est : {moy}")
#autrement
for k in res:
    #calculer la moyenne de chaque etudiant 
    s=sum(res.get(k))
    moy=round(s/len(res[k]),2)
    print(f"la moyenne de {k} est : {moy}")
print("******************Question2***********************")
#Question2
for k in res:
    #calculer la moyenne de chaque etudiant 
    s=sum(res.get(k))
    moy=round(s/len(res[k]),2)
    if(moy>=10):
        print(f"l'etudiant  de {k} a une moyenne > 10 ")
#Question3 
# trier par moyenne 
# convertyir le dict en list
l=list(res.items())
# trier la liste l par moyenne en ascending order
nbrE=len(l)
while True:
    x=False
    for i in range(0,nbrE-1):
        mi=round(sum(l[i][1])/3,2)
        miP=round(sum(l[i+1][1])/3,2)
        if(mi>miP):
            l[i],l[i+1]=l[i+1],l[i]
            x=True
    if x==False:
        break
print("le majorant de la classe est :",l[-1])
#Question 4 
moys=dict()
for nom in res:
    moys[nom]=round(sum(res[nom])/3,2)
print(moys)

