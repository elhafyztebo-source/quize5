#---------------------------------------------------------------
# -- 🧩 Exercice: Corriger le programme (version avec erreurs)
# -- Consigne :  
# -- Le programme suivant est censé :
# -- calculer la moyenne d’une liste de notes,
# -- afficher les élèves qui ont réussi (note ≥ 10),
# -- enregistrer ces notes dans un fichier passed.txt.
# -- Mais il contient plusieurs erreurs (syntaxe + logique).  
# -- 1. Corrige le code pour qu’il fonctionne.  
# -- 2. Exécute-le.  
# -- 3. Donne-moi ton code corrigé + ce qui t’a posé problème.
#---------------------------------------------------------------

grades = [12, 8, 15, 9, 10, 7, 18]

def calc_average(grade_list):
    total = 0
    for g in grade_list:
        total = total + g
    avg = total / len(grade_list)   # erreur 1
    return avg                # erreur 2

def get_passed_students(grades_list, min_grade=10):
    passed = []
    for note in grades_list :    # erreur 3 
        if note >= min_grade:     # erreur 4 
            passed.append(note)   # erreur 5
    return passed

average = calc_average(grades)
print("Moyenne de la classe:", average)   # erreur 6

passed_students = get_passed_students(grades)  # erreur 7
print("Notes des élèves qui ont réussi:", passed_students)  # erreur 8

with open("passed.txt", "w") as f:
    for n in passed_students:
        f.write(f"{n}" + "\n")   # erreur 9 (type)
