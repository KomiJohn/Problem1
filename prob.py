# Problème 1 : Somme des éléments distincts de deux ensembles

ensemble1 = [3, 1, 7, 9]
ensemble2 = [2, 4, 1, 9, 3]

# Conversion en ensembles pour supprimer les doublons
s1 = set(ensemble1)
s2 = set(ensemble2)

# Union des deux ensembles
union = s1.union(s2)

# Éléments distincts = union - intersection
distincts = union - (s1.intersection(s2))

# Somme des éléments distincts
somme = sum(distincts)

print("Éléments distincts :", distincts)
print("Somme des éléments distincts :", somme)
