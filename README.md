🛡️ Mini-SOC : Pipeline d'Automatisation de Détection d'Incidents
Ce projet est une démonstration technique d'un micro-système de détection et d'intervention (SOC - Security Operations Center). Il simule le cycle de vie complet du traitement d'une alerte de sécurité, de la collecte de données brute à la génération d'un rapport structuré exploitable par des équipes d'intervention.

🛠️ Architecture et Fichiers
Chaque fichier a un rôle stratégique qui démontre une compétence spécifique en Ingénierie DevOps et Cybersécurité :

monitor.py (Cerveau d'Automatisation) :
Usage : Interroge une API REST pour récupérer des logs d'utilisateurs et analyse les données en temps réel pour identifier des indicateurs de compromission (IOC).
Technicité : Maîtrise de la programmation Python, de la manipulation de structures JSON et de l'intégration d'API tierces.

incident.yaml (Artefact métier) :
Usage : Rapport d'incident généré automatiquement dès qu'une menace est détectée.
Technicité : Utilisation du format YAML, standard industriel pour l'interopérabilité entre les outils de sécurité (SOAR) et de ticketing.

Dockerfile (Conteneurisation) :
Usage : Définit l'environnement d'exécution isolé (image Python-Slim) pour garantir que l'outil fonctionne de manière identique sur n'importe quelle infrastructure.
Technicité : Expertise en Infrastructure as Code (IaC), optimisation de la surface d'attaque (image minimale) et portabilité logicielle.

.gitlab-ci.yml (Orchestration CI/CD) :
Usage : Automatise la chaîne de construction et de test du projet (build Docker et validation du script).
Technicité : Maîtrise des cycles de Continious Integration, permettant de valider la sécurité et la stabilité du code avant tout déploiement en production.

requirements.txt (Gestion des dépendances) :
Usage : Liste les bibliothèques externes nécessaires (requests, pyyaml).
Technicité : Rigueur dans la gestion du cycle de vie des logiciels et reproductibilité de l'environnement de développement.

Points clés :

- Transition de la simple automatisation de workflow (n8n) vers le développement logiciel industriel.
- Capacité à concevoir des solutions scalables et isolées via Docker.
- Intégration d'une démarche DevSecOps complète : Développer, Packager, Tester, Documenter.
