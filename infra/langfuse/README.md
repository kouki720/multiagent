# Langfuse (self-hosted)

## Démarrage
`docker compose up -d langfuse`

## Première connexion
1. Ouvrir http://localhost:3000
2. Créer un compte (premier utilisateur = admin)
3. Créer un projet → récupérer `LANGFUSE_PUBLIC_KEY` et `LANGFUSE_SECRET_KEY`
4. Les coller dans `.env`

## Vérification
- UI accessible sur http://localhost:3000
- Healthcheck : http://localhost:3000/api/public/health
