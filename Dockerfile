# 1. Image de base : on prend un Linux léger avec Python déjà installé
FROM python:3.12-slim

# 2. Dossier de travail : on crée un dossier /app dans le conteneur
WORKDIR /app

# 3. Installation des dépendances : on copie le fichier listant les bibliothèques
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copie du code : on met ton script dans le conteneur
COPY monitor.py .

# 5. Exécution : ce que fait le conteneur quand il s'allume
CMD ["python", "monitor.py"]