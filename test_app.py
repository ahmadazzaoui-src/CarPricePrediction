
import pytest
from utils import clean_price, annee_to_age, prepare_input_vector, get_feature_columns

def test_annee_to_age():
    assert annee_to_age("2020", annee_actuelle=2025) == 5
    assert annee_to_age(2020, annee_actuelle=2025) == 5

def test_prepare_input_vector_length():
    vec = prepare_input_vector(chev=6, annee=2019, carb='Diesel', 
                               boite='Manuelle', model='Dacia', kilom='10 000 - 14 999')
    assert len(vec) == 47

def test_prepare_input_vector_values():

    vec = prepare_input_vector(chev=10, annee=2021, carb='Diesel', 
                               boite='Manuelle', model='Logan', kilom='0 - 4 999')
    
    assert vec[0] == 10 
    assert vec[1] == 2  
    assert vec[2] == 1  
    assert vec[3] == 0  

def test_clean_price_invalid():
    assert clean_price("Prix non spécifié") == "prixnonspec"
    assert clean_price(None) == "prixnonspec"