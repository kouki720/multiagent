# Definition of Done

Une tâche est "Done" quand :
- Le code est sur une branche dédiée et passe par une PR revue par un autre membre.
- Lint + type-check + tests passent en local et en CI.
- Les tests couvrent le comportement ajouté (au moins un test de fumée).
- La documentation concernée est mise à jour (README, docs/).
- Aucun secret n'est commité (variables dans `.env`, `.env.example` à jour).
- Les logs sont en JSON structuré et ne contiennent ni secret ni donnée personnelle.
- Le critère de validation de l'étape est vérifié et noté dans la PR.
