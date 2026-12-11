---
description: Enquête méthodique sur un bug
---
Bug signalé : $ARGUMENTS

Procède dans cet ordre. Tu peux écrire des
tests, jamais modifier le code de production :

1. Localiser : fichiers et fonctions.
2. Historique : git log sur ces fichiers.
3. Hypothèses : 2 ou 3 causes classées.
4. Reproduire : un test qui échoue.
5. Conclure : cause, fichier:ligne,
   correctif proposé (sans l'appliquer).

Si tu ne reproduis pas, dis-le.