# utils.py

def clean_price(x):
    """Nettoie le prix pour le convertir en entier."""
    if not isinstance(x, str):
        return 'prixnonspec'
    
    # Note: La logique ici reprend celle de ton script original
    try:
        # Simulation du nettoyage original
        # Attention: x.replace() ne modifie pas x en place, il faut réassigner
        x = x.replace("\u202f", "") 
        
        # Logique d'extraction basée sur la position (à adapter si le format change)
        y = list(x)[:-7] + list(x)[-6:-3]
        s = ''.join(map(str, y))
        n = len(y)
        
        if n < 5 or n > 6:
            return 'prixnonspec'
        else:
            return int(str(s).replace(' ', '')) # Sécurité supplémentaire pour les espaces
    except (ValueError, IndexError):
        return 'prixnonspec'

def annee_to_age(annee_modele, annee_actuelle=2025):
    """Convertit l'année modèle en âge."""
    try:
        return annee_actuelle - int(annee_modele)
    except ValueError:
        return None

def get_feature_columns():
    """Retourne la liste ordonnée des colonnes utilisées par le modèle."""
    return [
       'Cheval', 'Age', 'Diesel', 'Essence',
       'Hybride', 'Automatique',
       'Manuelle', 'Dokker', 'Duster',
       'Logan', '0 - 4 999', '10 000 - 14 999',
       '100 000 - 109 999', '110 000 - 119 999',
       '120 000 - 129 999', '130 000 - 139 999',
       '140 000 - 149 999', '15 000 - 19 999',
       '150 000 - 159 999', '160 000 - 169 999',
       '170 000 - 179 999', '180 000 - 189 999',
       '190 000 - 199 999', '20 000 - 24 999',
       '200 000 - 249 999', '25 000 - 29 999',
       '250 000 - 299 999', '30 000 - 34 999',
       '300 000 - 349 999', '35 000 - 39 999',
       '350 000 - 399 999', '40 000 - 44 999',
       '400 000 - 449 999', '45 000 - 49 999',
       '450 000 - 499 999', '5 000 - 9 999',
       '50 000 - 54 999', '55 000 - 59 999',
       '60 000 - 64 999', '65 000 - 69 999',
       '70 000 - 74 999', '75 000 - 79 999',
       '80 000 - 84 999', '85 000 - 89 999',
       '90 000 - 94 999', '95 000 - 99 999',
       'Plus de 500 000'
    ]

def prepare_input_vector(chev, annee, carb, boite, model, kilom):
    """Prépare le vecteur d'entrée pour le modèle."""
    ls3 = get_feature_columns()
    ls = [0] * len(ls3)
    
    age = 2023 - int(annee) # Note: Garder 2023 pour la cohérence avec ton modèle entraîné
    
    ls[0] = int(chev)
    ls[1] = age
    
    # One-hot encoding manuel
    # On utilise try/except ou on vérifie si l'élément est dans la liste
    if carb in ls3: ls[ls3.index(carb)] = 1
    if boite in ls3: ls[ls3.index(boite)] = 1
    if model in ls3: ls[ls3.index(model)] = 1
    if kilom in ls3: ls[ls3.index(kilom)] = 1
    
    return ls