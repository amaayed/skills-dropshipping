---
name: calcul-marge
description: Calcule la marge réelle d'un produit en dropshipping (TVA, livraison, douane, paiement, remboursements, publicité), le coût publicitaire maximum et le ROAS minimum. À utiliser dès que l'utilisateur parle de marge, prix de vente, rentabilité, CPA ou ROAS.
---

# Calcul de marge

## Données

Obligatoires : prix de vente TTC, coût du produit, livraison payée par le vendeur.
À demander ou à supposer, en le disant :
- TVA : 20 % en France, 0 si le vendeur est en franchise de TVA
- Frais de paiement : 2,9 % + 0,30 € par défaut, à remplacer par le vrai tarif
- Remboursements : 5 % par défaut
- Publicité par vente (CPA) : 0 si inconnue
- Douane : voir ci-dessous

## Douane (France, vérifié en décembre 2026)

Pour un colis expédié depuis un pays hors Union européenne et valant 150 € ou moins : droit forfaitaire de 3 € par catégorie d'article, plus 2 € de frais de traitement. Donc 5 € pour un colis à un seul type d'article, si le vendeur les prend en charge.
Stock déjà dans l'Union européenne : 0 €.
Ces règles changent : vérifie sur douane.gouv.fr si la recherche web est disponible.

## Calcul

Lance le script, ne calcule pas de tête :

```bash
python3 scripts/marge.py --prix 39.90 --produit 9 --livraison 3 --douane 5 --pub 10
```

Options : `--tva 20 --frais-pct 2.9 --frais-fixe 0.30 --remboursement 5`

Hypothèse prudente du script : lors d'un remboursement, le produit, la livraison et les frais de paiement sont perdus.
Sans exécution de code, applique ces formules et montre chaque étape :
- CA net = prix TTC / (1 + TVA) × (1 − taux de remboursement)
- CPA maximum = CA net − produit − livraison − douane − frais de paiement
- Bénéfice = CPA maximum − publicité
- ROAS minimum = prix TTC / CPA maximum

## Répondre

1. Bénéfice par vente et verdict : rentable, fragile ou à perte
2. Tableau des coûts
3. CPA maximum et ROAS minimum, expliqués simplement
4. Trois scénarios : prix actuel, prix + 10 %, publicité + 30 %
5. Hypothèses utilisées

« Fragile » = bénéfice positif mais inférieur à 10 % du prix TTC.
Précise que les charges sociales, l'impôt et les abonnements ne sont pas inclus. Ceci n'est pas un conseil comptable.
