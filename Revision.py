resultats = {"Ahmed": [12, 14, 16],"Sara": [17, 18, 15], "Youssef": [8, 10, 9],"Salma": [14, 16, 13]}
print(type(resultats))
print(resultats)
#dict => sequence => ensemble de données stockées dans une seule variable complexe
#ensemble => on peut y acceder elet par elet en utilisant la boucle for 

#un dictionnaires est divisé en 
#***  liste de clé : list(nomDict.keys())
#***  liste de values : list(nomDict.values())
#***  liste de tuples (chaque tuple contient deux element : element[0]=> la clé et element[1]=>valeur)
#**************************parcourir par clé 
for k in resultats.keys():
    print(k,resultats.get(k),sep="=>")
#autrement 
for k in resultats:
    print(k,resultats.get(k),sep="=>")
print("**************************parcourir par valeur*************")
for v in resultats.values():
    print(v)
print("**************afficher la liste des items *************")
for t in resultats.items():
    print(t)



l=[12,10,30,60]
s=sum(l)
s=0 
for x in l:
    s=s+x 