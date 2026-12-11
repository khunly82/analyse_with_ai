name: Analyse SQL lente
description: Analyse les lenteurs liées à la base
  (requêtes lentes, N+1, index manquants).
  À utiliser quand on signale une lenteur.
---
## Méthode
1. Repérer les relations lues dans une boucle
   sans selectinload : N+1 probable.
2. Récupérer le SQL généré (echo=True).
3. Lancer le plan d'exécution :
   bash .opencode/skills/analyse-sql-lente/
        scripts/explain.sh "<requête>"
4. Seq Scan sur grosse table : index manquant.
   Lire .opencode/skills/analyse-sql-lente
## Rapport
Par problème : fichier:ligne, requête, plan,
cause, correctif. Classé par impact.
