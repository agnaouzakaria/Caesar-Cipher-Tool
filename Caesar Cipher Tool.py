# chiffrement par cesar
import random
import string


def chiff():
    print("\n")
    print("╔════════════════════════════╗")
    print("║ chiffrement  des  alphabet ║")
    print("╚════════════════════════════╝\n")  
    k=int(input("Entrer le cle de chiffrement : "))
    txt=input("Text : ")
    liste=[]
    for i in txt:

        if i ==' ':
            liste.append(' ')
        elif check_txt(i) or i.isdigit():
            liste.append(i)
        elif i.isupper():
            liste.append(chr((ord(i) + k - ord('A') )%26 +ord('A')))
        else:
            liste.append(chr((ord(i) + k - ord('a') )%26 +ord('a')))
    print(''.join(liste))

def dechif():
    print("\n")
    print("╔════════════════════════════╗")
    print("║ Dechiffrement des alphabet ║")
    print("╚════════════════════════════╝\n")    
    k=int(input("Entrer le cle de chiffrement : "))
    txt=input("Text : ")
    liste=[]
    for i in txt:
        if i ==' ':
            liste.append(' ')
        elif i.isupper():
            liste.append(chr((ord(i) - k - ord('A') )%26 +ord('A')))
        elif check_txt(i) or i.isdigit():
            liste.append(i)
        else:
            liste.append(chr((ord(i) - k - ord('a') )%26 +ord('a')))
    print(''.join(liste))





def chiff_game(txt,k):
    print("\n")
    liste=[]
    for i in txt:
        if i ==' ':
            liste.append(' ')
        elif check_txt(i) or i.isdigit():
            liste.append(i)
        elif i.isupper():
            liste.append(chr((ord(i) + k - ord('A') )%26 +ord('A')))
        else:
            liste.append(chr((ord(i) + k - ord('a') )%26 +ord('a')))
    return(''.join(liste))  

def dechiff_game(txt,k):
    liste=[]
    for i in txt:
        if i ==' ':
            liste.append(' ')
        elif check_txt(i) or i.isdigit():
            liste.append(i)
        elif i.isupper():
            liste.append(chr((ord(i) - k - ord('A') )%26 +ord('A')))
        else:
            liste.append(chr((ord(i) - k - ord('a') )%26 +ord('a')))
    return(''.join(liste))   





def game():
    print('\n')
    k=random.choice([1,2,3,4,5,6,7,8,9,10])
    txt=random.choice(['hello','Hello','Cesar','Maroc','Morocco','USA','Monaco','Hakimi','Madrid','Beni Mellal','Casa blanca','EST BM','Informatique'])
    print(chiff_game(txt,k))
    while True:
        cle=int(input("Cle : "))
        if cle!=k:
            print("Faux\n")
        else :
            print('\nTrue')
            print(dechiff_game(chiff_game(txt,k),cle))
            break



def check_txt(i):
   txt_str=string.punctuation
   return i in txt_str



def menu():
    print("\n")
    while True:
        try:          
            choix=int(input("1 - Chiffrement \n2 - Dechiffrement \n3- Game de dechiffrenebt \n4 - Exit \n  Entrer sa choix : "))
            print("\n")
            if choix not in [1,2,3,4]:
                print("choix invalide ")
                continue
        except:
            print("choix invalide ")
            continue
        if choix==1:
            chiff()
        elif choix==2:
            dechif()
        elif choix==3:
            game()
        elif choix==4:
            exit('Fin programme ')

menu()


