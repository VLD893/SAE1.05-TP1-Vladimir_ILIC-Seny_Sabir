import csv

communes_2008=[]
with open('donnees_2008.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2008.append(row)
# on ouvre le fichier

communes_2008=[[communes_2008[i+1][0],int(communes_2008[i+1][9])] for i in range(len(communes_2008)-1)]
#on garde les donnees utile(code region, population totale en int)


communes_2016=[]
with open('donnees_2016.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2016.append(row)

communes_2016=[[communes_2016[i+1][0],int(communes_2016[i+1][9])] for i in range(len(communes_2016)-1)]


communes_2021=[]
with open('donnees_2021.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        communes_2021.append(row)

communes_2021=[[communes_2021[i+1][0],int(communes_2021[i+1][5])] for i in range(len(communes_2021)-1)]


communes_2023=[]
with open('donnees_2023.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        communes_2023.append(row)

communes_2023=[[communes_2023[i+1][0],int(communes_2023[i+1][10])] for i in range(len(communes_2023)-1)]
# on fais pareille pour les aures annees


P2008=0
P2016=0
P2021=0
P2023=0
#on initialise les populations

for i in range(len(communes_2008)):
    if communes_2008[i][0]=='11':
        P2008=P2008+communes_2008[i][1]

for i in range(len(communes_2016)):
    if communes_2016[i][0]=='11':
        P2016=P2016+communes_2016[i][1]

for i in range(len(communes_2021)):
    if communes_2021[i][0]=='11':
        P2021=P2021+communes_2021[i][1]

for i in range(len(communes_2023)):
    if communes_2023[i][0]=='11':
        P2023=P2023+communes_2023[i][1]
#selectionne l'ile de france(11) et on garde sa population

dates=[2008,2016,2021,2023]
IDF_pop=[P2008,P2016,P2021,P2023]
#on creer les listes pour le graphiques

print(dates)
print(IDF_pop)

augmentation = P2023 - P2008
pourcentage = (augmentation / P2008) * 100

print('Entre les fichiers 2008 et 2023 :', augmentation,'personnes comptées en plus')
print('Augmentation en pourcentage :',pourcentage,'%')

from matplotlib import pyplot as plt

plt.plot(dates,IDF_pop,color='b')
#on trace la courbe
plt.scatter(dates,IDF_pop,color='b')
#on affiche les points
plt.title("Evolution de la population en Ile-de-France")
plt.ylabel('Population')
plt.xlabel('Annees')
#on met les titres

plt.show()
