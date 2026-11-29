
from datetime import datetime


def valider_entree(mdp: str) -> None:
    
    if len(mdp) < 8:
        raise ValueError(
            f"Erreur : Le mot de passe doit contenir au moins 8 caractères "
            f"(reçu : {len(mdp)})."
        )
    for char in mdp:
        if not (('0' <= char <= '9') or ('A' <= char <= 'Z')):
            raise ValueError(
                f"Erreur : Caractère invalide '{char}'. "
                f"Seuls les chiffres 0-9 et les lettres majuscules A-Z sont autorisés."
            )



def decaler_caractere(char: str, pas: int) -> str:
    
    if '0' <= char <= '9':
        return chr((ord(char) - ord('0') + pas) % 10 + ord('0'))
    elif 'A' <= char <= 'Z':
        return chr((ord(char) - ord('A') + pas) % 26 + ord('A'))
    return char

    
def encoder(mdp: str, heure_forcee: str = None) -> str:
    
    
    valider_entree(mdp)

    heure_str = heure_forcee if heure_forcee else datetime.now().strftime("%H%M%S")
    sel = heure_str[::-1]           
    chaine = mdp + sel             
    chaine = chaine[::-1]           

    
    chaine = "".join(
        decaler_caractere(c, 1) for c in chaine
    )                              

    
    longueur = len(chaine)
    milieu = (longueur + 1) // 2    
    gauche = chaine[:milieu]        
    droite = chaine[milieu:]        

    return droite + gauche         
    
if __name__ == "__main__":
    print("\n" + "-" * 60)
    print("  CHIFFREMENT EN TEMPS RÉEL")
    print("-" * 60)

    while True:
        try:
            mdp_utilisateur = input("\nEntrez un mot de passe à chiffrer (ou 'q' pour quitter) : ").strip()
            if mdp_utilisateur.lower() == 'q':
                print("Au revoir !")
                break

            mdp_utilisateur = mdp_utilisateur.upper()

            heure_actuelle = datetime.now().strftime("%H:%M:%S")
            code = encoder(mdp_utilisateur)

            print(f"  Mot de passe  : {mdp_utilisateur}")
            print(f"  Heure utilisée: {heure_actuelle}")
            print(f"  Code chiffré  : {code}")

        except ValueError as e:
            print(f"  ⚠️  {e}")
        except KeyboardInterrupt:
            print("\nInterrompu. Au revoir !")
            break
