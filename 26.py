"""
Autors: Elza Jansone
Datums: 02/12/2026
Spēles mērķis: aprēķināt uzbrukuma punktus pēc konkrētas formulas
"""
# Programma prasa ievadīt vārdu, tad spēku un visbeidzot veiksmes koeficientu.
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

# Programma aprēķina rezultātu pēc konkrētas formulas izmantojot integer division un exponentation.
rezultats = ((speks ** 5) * veiksme ) // 2

# Programma izdod rezultātu teikumā.
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")