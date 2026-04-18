import requests
import yaml  # Nouvelle bibliothèque

def generate_incident_report(user_data):
    # On structure les données de l'incident
    report = {
        'incident_id': 'SOC-2026-001',
        'severity': 'HIGH',
        'timestamp': '2026-04-18', # Date fixe pour le test
        'target': user_data['username'],
        'details': {
            'full_name': user_data['name'],
            'email': user_data['email'],
            'status': 'Compromis',
            'recommendation': 'Isoler le compte immédiatement'
        }
    }
    
    # On écrit le fichier incident.yaml
    with open('incident.yaml', 'w', encoding='utf-8') as file:
        yaml.dump(report, file, default_flow_style=False, allow_unicode=True)
    print("--> Rapport incident.yaml généré avec succès.")


def fetch_security_data():
    # URL de test simulant notre source de données (SIEM/Logs)
    url = "https://jsonplaceholder.typicode.com/users"
    
    try:
        # On lance la requête GET
        response = requests.get(url)
        
        # Le code 200 signifie "OK". En Cyber, on vérifie TOUJOURS le statut.
        if response.status_code == 200:
            data = response.json()
            print(f"Connexion réussie ! {len(data)} entrées récupérées.\n")
            
            for user in data:
                username = user.get('username')
                if username == "Bret":
                    print(f"!!! [ALERT] Intrus détecté : {username} !!!")
                    # C'est ici qu'on déclenchera l'étape suivante : le rapport
                    generate_incident_report(user) # Appel de la fonction
                else:
                    print(f"[LOG] Analyse de l'utilisateur : {username} - RAS")
        else:
            print(f"Erreur lors de l'accès : {response.status_code}")
            
    except Exception as e:
        print(f"Erreur critique système : {e}")

if __name__ == "__main__":
    fetch_security_data()