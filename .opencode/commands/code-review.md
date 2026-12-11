---
description: Code review des changements depuis le dernier commit
---

Relis le code qui a changé depuis le dernier commit. Ne modifie
aucun fichier : tu proposes, tu n'appliques pas. Si un focus est
donné, priorise-le sans ignorer le reste : $ARGUMENTS

## Contexte

Dernier commit :
!`git log -1 --oneline`

Fichiers modifiés (suivis et non suivis) :
!`git status --short`

Résumé du diff :
!`git diff HEAD --stat`

## Diff

!`git diff HEAD`

Les fichiers non suivis (`??`) n'apparaissent pas dans le diff :
lis-les directement.

## Ce que tu cherches

- Bugs, cas limites (vide, null, erreurs), régressions.
- Conventions du projet (AGENTS.md) : montants en centimes (int),
  aucun accès à la session dans un router, logique dans
  services/ et repositories/.
- Tests : ce qui change est-il couvert ? Quel test manque ?
- Sécurité et fuites d'information (logs, erreurs, secrets).

## Sortie

Des constats classés Bloquant / Important / Mineur, chacun avec
fichier:ligne et le correctif proposé. Pas de résumé du diff.
Termine par ce que tu n'as pas pu vérifier. Si tout est propre,
dis-le en une ligne.
