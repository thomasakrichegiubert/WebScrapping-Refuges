
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time
import csv

chrome_options = Options()
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

monpilote = webdriver.Chrome(options=chrome_options)
print('Chrome démarré')

monpilote.get('https://www.refuges.info/point_formulaire_recherche')
time.sleep(2)

monpilote.get('https://www.refuges.info/point_recherche?limite=100000')
time.sleep(10)
listZoneLigne = WebDriverWait(monpilote, timeout=60).until(expected_conditions.presence_of_all_elements_located((By.XPATH,'//div[@class="table"]/div[@class="tr"]')))

a = []
b = []
d = []

for ligne in listZoneLigne:
    nom_elem = ligne.find_element(By.XPATH,'.//b/a')
    nom = nom_elem.text
    url = nom_elem.get_attribute('href')

    massif_elem = ligne.find_element(By.XPATH,'.//div[@class="td"][2]')
    massif = massif_elem.text

    if nom != "":
        a.append(nom)
        b.append(url)
        d.append(massif)

print('Nombre :', len(a))

c = []
c.append(['Nom', 'Massif', 'URL'])

for i in range(len(a)):
    r = [a[i], d[i], b[i]]
    c.append(r)
    print(r)

fichier = open("thomasakrichegiubert.csv", "w")
écrivain = csv.writer(fichier, delimiter=",")
écrivain.writerows(c)
fichier.close()
print("Fichier enregistré")

input("Presser une touche pour quitter...")     
