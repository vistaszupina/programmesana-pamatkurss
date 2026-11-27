# Programma prasa ievadīt spēlētāja vārdu
speletaja_vards = str(input("Spēlētāja vārds: "))
# Programma prasa ievadīt sākotnējo pretinieka hp daudzumu
pretinieka_hp = int(input("Pretinieka sākotnējais hp daudzums: "))
# Programma prasa ievadīt uzbrukuma jaudu
uzbrukuma_jauda = int(input("Uzbrukuma jauda: "))
# Programma hp daudzumu dala ar jaudu
atlikusais_hp = pretinieka_hp / uzbrukuma_jauda
# Programma izvada spēlētāja vārdu un pretinieka atlikušo hp
print("Spēlētājs", speletaja_vards, "izdara", uzbrukuma_jauda, "punktu lielu uzbrukumu un pretiniekam paliek", atlikusais_hp, "punkti.")
