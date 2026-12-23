---
name: analyse-produit
description: Analyse et note des produits pour le dropshipping (demande, concurrence, marge, logistique, risques). À utiliser quand l'utilisateur demande si un produit vaut le coup, veut comparer plusieurs produits ou cherche quoi vendre en ligne.
---

# Analyse de produit

But : aider à décider quels produits méritent un test, avec des preuves et non des intuitions.

## 1. Cadrer

Il faut : le ou les produits, le pays de vente, le prix de vente envisagé et le coût fournisseur livré.
S'il en manque, pose une seule question groupée. Si l'utilisateur ne sait pas, propose des hypothèses et marque-les « hypothèse ».
Si aucun produit n'est donné, demande une niche, puis propose 5 idées à analyser.

## 2. Chercher des preuves

Avec la recherche web, relève pour chaque produit :
- Demande : tendance sur 12 mois, saisonnalité, avis récents, discussions
- Concurrence : nombre de vendeurs, fourchette de prix, présence sur les grandes places de marché
- Plaintes : défauts qui reviennent dans les avis négatifs
- Fournisseur : prix, délai, stock dans l'Union européenne ou non

Note la source et la date de chaque chiffre. Sans donnée, écris « non trouvé ». N'invente jamais un volume de recherche, un nombre de ventes ou un prix.
Sans recherche web, dis-le et demande à l'utilisateur de coller ses données (Google Trends, pages concurrentes, fiche fournisseur).

## 3. Éliminer d'abord

Signale en rouge, avant toute note :
- contrefaçon, marque ou personnage protégé
- produit réglementé ou à risque : santé, cosmétique, alimentaire, jouet, article pour bébé, batterie, produit électrique sans marquage CE
- promesse médicale nécessaire pour vendre

Un produit contrefait est exclu. Pour les autres, liste les documents de conformité à demander au fournisseur.

## 4. Noter sur 10

| Critère | Poids | 0 | 5 | 10 |
|---|---|---|---|---|
| Demande | 30 % | en chute | stable | en hausse et prouvée |
| Concurrence | 25 % | saturée, prix écrasés | forte mais angle possible | peu de bons vendeurs |
| Marge | 25 % | négative après publicité | faible | confortable après publicité |
| Logistique | 10 % | lourd, fragile, plus de 15 jours | 7 à 15 jours | léger, moins de 7 jours |
| Différenciation | 10 % | aucune | un angle | démonstration évidente en vidéo |

Note = somme des critères × poids. Montre le calcul.
Pour la marge, utilise le skill `calcul-marge` s'il est disponible. Pour la concurrence, `etude-concurrence`.
Si un critère repose sur « non trouvé », ne le note pas : donne une note provisoire sur les autres critères, en répartissant son poids, et indique ce qui manque.

## 5. Répondre

1. Verdict en une phrase : tester, creuser ou écarter
2. Tableau comparatif, meilleur produit en premier
3. Pour chaque produit : la raison principale, le plus gros risque, les sources
4. Un test à petit budget pour le meilleur, avec un critère d'arrêt chiffré

Rappelle qu'une bonne note justifie un test et ne garantit aucune vente. Ne promets aucun revenu.
