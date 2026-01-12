# test_app.py
import pytest
from utils import clean_price, annee_to_age, prepare_input_vector, get_feature_columns

def test_annee_to_age():
    # Test basique
    assert annee_to_age("2020", annee_actuelle=2025) == 5
    # Test avec entier
    assert annee_to_age(2020, annee_actuelle=2025) == 5

def test_prepare_input_vector_length():
    # Vérifie que le vecteur a toujours la bonne taille (47 colonnes)
    vec = prepare_input_vector(chev=6, annee=2019, carb='Diesel', 
                               boite='Manuelle', model='Dacia', kilom='10 000 - 14 999')
    assert len(vec) == 47

def test_prepare_input_vector_values():
    # Vérifie que les valeurs sont placées aux bons endroits
    # Index connus basés sur get_feature_columns():
    # Cheval = 0, Age = 1, Diesel = 2
    
    vec = prepare_input_vector(chev=10, annee=2021, carb='Diesel', 
                               boite='Manuelle', model='Logan', kilom='0 - 4 999')
    
    assert vec[0] == 10 # Cheval
    assert vec[1] == 2  # Age (2023 - 2021)
    assert vec[2] == 1  # Diesel (index 2)
    assert vec[3] == 0  # Essence (index 3) devrait être 0

def test_clean_price_invalid():
    # Vérifie que les données invalides sont gérées
    assert clean_price("Prix non spécifié") == "prixnonspec"
    assert clean_price(None) == "prixnonspec"