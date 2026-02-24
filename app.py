#print([i for i in range(1, 21)])

#print(["FizzBuzz" if i%3==0 and i%5==0 else "Fizz" elif i%3==0 "Buzz" elif i%5==0 else i for i in range(1, 31)])

#print(["FizzBuzz" if i%3==0 and i%5==0 else "Fizz" if i%3==0 else "Buzz" if i%5==0 else i for i in range(1, 31)])

#print(["FizzBuzz" if i%15==0 else "Fizz" if i%3==0 else "Buzz" if i%5==0 else i for i in range(1, 31)])

# num=int(input("Inserisci un numero: "))
# def pari(n):
#     return n%2==0

# print(pari(num))

'''
Stampi a schermo un report contenente:
- Numero totale di caratteri
- Numero totale di segni di punteggiatura (. , ; : ! ?)
- Numero totale di spazi
- Numero totale di parole
- La parola più lunga
- La parola più corta
- La parola che si ripete più frequentemente
'''

punteggiatura=[".", ",", ";", ":", "!", "?"]

percorso=input("Inserisci il percorso (specifica.txt): ")

with open(percorso, "r") as f:
    contenuto_file=f.read()
    parole=contenuto_file.split()

num_caratteri=len(contenuto_file)
num_spazi=contenuto_file.count(" ")
num_parole=len(parole)
num_punteggiatura=0

for lettera in contenuto_file:
    if lettera in ". , ; : ! ?":
        num_punteggiatura+=1


pLunga=""
for parola in parole:
    parola_pulita1=parola
    if parola[-1] in punteggiatura:
        parola_pulita1=parola[:-1]
    if len(parola_pulita1)>len(pLunga):
        pLunga=parola

pCorta=parole[0]
for parola in parole:
    if len(parola)<len(pCorta):
        pCorta=parola

pRipetuta=parole[0]
for parola in parole:
    parola_pulita2=parola
    if parola[-1] in punteggiatura:
        parola_pulita2=parola[:-1]
    if parole.count(parola_pulita2)>parole.count(pRipetuta):
        pRipetuta=parola

print(f"Numero di caratteri: {num_caratteri}")
print(f"Numero di segni di punteggiatura: {num_punteggiatura}")
print(f"Numero di spazi: {num_spazi}")
print(f"Numero di parole: {num_parole}")
print(f"Parola più lunga: {pLunga}")
print(f"Parola più corta: {pCorta}")
print(f"Parola ripetuta più frequentemente: {pRipetuta}")
