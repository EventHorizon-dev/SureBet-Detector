from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.coteur.com/cotes-foot")

    nombre_de_pages_a_parcourir = 41
    tous_les_matchs = []

    # Liste des matchs présentant un arbitrage possible
    surebets = []

    for page in range(1, nombre_de_pages_a_parcourir + 1):
        print(f"\n--- Traitement de la page {page} ---")

        time.sleep(3)

        donnees_page = driver.execute_script("""
            const matchRows = document.querySelectorAll('.match-row');
            let resultats = [];

            matchRows.forEach(row => {
                const equipe1El = row.querySelector('[class*="me-2"], [id*="me-2"], [data-v*="me-2"]');
                const equipe1 = equipe1El ? equipe1El.textContent.trim() : "Équipe 1";

                const equipe2El = row.querySelector('[class*="ms-2"], [id*="ms-2"], [data-v*="ms-2"]');
                const equipe2 = equipe2El ? equipe2El.textContent.trim() : "Équipe 2";

                const cotesElements = row.querySelectorAll('span.odd-value');
                const cotes = Array.from(cotesElements).map(el => el.textContent.trim());

                resultats.push({
                    match: equipe1 + " vs " + equipe2,
                    cotes: cotes
                });
            });

            return resultats;
        """)

        # --- Application de la formule d'arbitrage ---
        for item in donnees_page:
            cotes = item['cotes']

            # On ne calcule que si on a bien 3 cotes numériques
            if len(cotes) >= 3:
                try:
                    cote1, cote2, cote3 = float(cotes[0]), float(cotes[1]), float(cotes[2])
                    somme = 1/cote1 + 1/cote2 + 1/cote3

                    # Évite les divisions par zéro ou valeurs nulles
                    if cote1 > 0 and cote2 > 0 and cote3 > 0:
                        item['somme_inverse'] = round(somme, 4)
                        if somme < 1:
                            item['gain_pct'] = round((1/somme - 1) * 100, 2)
                            surebets.append(item)
                except ValueError:
                    # Cote non convertible en nombre (ex: texte vide)
                    pass

        print(f"Matchs trouvés sur cette page : {len(donnees_page)}")
        tous_les_matchs.extend(donnees_page)

        if page < nombre_de_pages_a_parcourir:
            try:
                bouton_suivant = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, 'a.page-link[rel="next"]'))
                )
                driver.execute_script("arguments[0].click();", bouton_suivant)
                time.sleep(3)
            except Exception as e:
                print("Fin de la pagination atteinte ou bouton 'Suivant' introuvable :", e)
                break

    # --- Affichage final ---
    print(f"\n=== RÉSULTATS GLOBAUX ({len(tous_les_matchs)} matchs au total) ===")
    for index, item in enumerate(tous_les_matchs, start=1):
        somme = item.get('somme_inverse', 'N/A')
        print(f"Match n°{index} : {item['match']}")
        print(f"Cotes : {item['cotes']} | Somme 1/cotes : {somme}")
        print("-" * 40)

    # --- Affichage des arbitrages trouvés ---
    print(f"\n=== SUREBETS DÉTECTÉS ({len(surebets)}) ===")
    for item in surebets:
        print(f"⚡ {item['match']}")
        print(f"   Cotes : {item['cotes']} | Somme : {item['somme_inverse']} | Gain théorique : {item['gain_pct']}%")
        print("-" * 40)

except Exception as e:
    print("Une erreur est survenue :", e)

finally:
    driver.quit()
