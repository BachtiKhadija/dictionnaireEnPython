ventes = {
    "Magasin_A": [1200, 1500, 1800],
    "Magasin_B": [900, 1100, 1300],
    "Magasin_C": [2000, 2200, 1900],
    "Magasin_D": [800, 750, 950],
    "Magasin_E": [1600, 1700, 1800]
}
#Question1
moys={}
for k in ventes:
    ch=ventes[k]
    mo=round(sum(ch)/len(ch),2)
    moys[k]=mo 
print(moys)
for mag,ch in moys.items():
    print(mag,ch,sep=" => ")
#Question2
print("*******************Question2************")
for mag,ch in moys.items():
    if ch>=1200:
        print(mag,ch,sep=" => ")
#question3
print("*******************max ch************")
maxCh=0 
maxMagasin=""
for mag,ch in moys.items():
    if ch>=maxCh:
        maxCh=ch
        maxMagasin=mag
print("max ch est : ",maxCh)
print("magasin avec meilleur CH est :",maxMagasin)
#Question4
print("*******************moyenne des ventes************")
moyG=0
for mag,ch in moys.items():
    moyG=moyG+ch
moyG=round(moyG/len(moys),2)
print("la moyenne est : ",moyG)
#question 5 deja realisé

"""
moys={}
for k in ventes:
    ch=ventes[k]
    mo=round(sum(ch)/len(ch),2)
    moys[k]=mo 
print(moys)"""

#QUESTION 6  
print("magasin avec ch  < la moyenne ")
for mag,ch in moys.items():
    if ch<moyG:
        print(mag," elle a un ch inferieur a la moyenne qui vaut : ",moyG)