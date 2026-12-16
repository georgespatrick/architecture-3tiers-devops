# Architecture Web 3-Tiers Conteneurisée & CI/CD

Ce projet déploie une architecture web multi-services isolée sur un réseau privé Docker :
- **Reverse Proxy (`Nginx`)** : Point d'entrée unique exposant l'application sur le port `8085`.
- **Backend (`Python Flask`)** : Application conteneurisée tournant sous un utilisateur non-root (`devopsuser`).
- **Base de données (`PostgreSQL 15`)** : Persistance des données garantie par un volume nommé (`donnees_postgres`).
- **Sécurité & CI/CD** : Secrets isolés via `.env` (ignoré par `.gitignore`) et validation automatique du build Docker et de Docker Compose avec **GitHub Actions**.

## Lancer le projet en local
```bash
cp .env.example .env
docker compose up -d --build
```
