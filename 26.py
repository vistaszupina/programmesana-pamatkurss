"""
Autors: Elza Jansone
Datums: 02/12/2026
Spēles mērķis: aprēķināt uzbrukuma punktus pēc konkrētas formulas
"""

vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

rezultats = ((speks ** 5) * veiksme ) // 2

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")