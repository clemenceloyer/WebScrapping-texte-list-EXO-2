from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import csv
import time

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option(
    'prefs', {'profile.managed_default_content_settings.media_stream': 2}
)
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_extension('./ublock.crx')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')
options.add_argument(
    '--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies'
)
options.add_argument('--autoplay-policy=user-required')

ua = UserAgent()
user_agent = ua.random
options.add_argument(f'user-agent={user_agent}')

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://www.brets.fr/fr/chips')
print('Page Brets ouverte')
time.sleep(8)

listProduits = WebDriverWait(monpilote, timeout=20).until(
    expected_conditions.presence_of_all_elements_located(
        (By.XPATH, "//a[contains(@href, '/fr/chips/')]")
    )
)
print('Nombre trouvé :', len(listProduits))

listNoms = []
listNoms.append(['Nom Produit'])
listLiens = []
listLiens.append(['Lien Produit'])

for x in listProduits:
    try:
        nom  = x.text
        lien = x.get_attribute('href')
        if nom != '':
            listNoms.append([nom])
            listLiens.append([lien])
            print(nom)
    except:
        print('Produit ignoré')

e = []
for i in range(len(listNoms)):
    x = listNoms[i][0]
    y = listLiens[i][0]
    r = [x, y]
    e.append(r)

print(e)

fichier  = open('brets.csv', 'w', newline='', encoding='utf-8')
ecrivain = csv.writer(fichier, delimiter=',')
ecrivain.writerows(e)
fichier.close()

print('Fichier CSV enregistré : brets.csv')
input('Presser une touche pour quitter...')
monpilote.quit()
