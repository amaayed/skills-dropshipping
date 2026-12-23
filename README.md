# Skills Claude pour le dropshipping

Trois skills gratuits, en français, pour analyser un produit **avant** de dépenser en publicité.

| Skill | Ce qu'il fait |
|---|---|
| `analyse-produit` | Note tes produits sur 10 et explique pourquoi |
| `calcul-marge` | Calcule ton bénéfice réel, ton CPA maximum et ton ROAS minimum |
| `etude-concurrence` | Compare les vendeurs et trouve un angle pour te démarquer |

## Installation dans Claude (web ou ordinateur)

1. Télécharge les trois fichiers du dossier [`zips`](zips).
2. Dans les paramètres de Claude, vérifie que l'exécution de code et la création de fichiers sont activées.
3. Ouvre https://claude.ai/plugins, clique sur **Add**, puis **Upload plugin**.
4. Envoie un fichier ZIP. Recommence pour les deux autres.

Si tu vois encore **Customize** dans le menu : Customize > Skills > **+** > Create skill > Upload a skill.

Aide officielle : https://support.claude.com/en/articles/12512180

## Installation dans Claude Code

Depuis le dossier de ce dépôt :

```bash
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/
```

## Exemples à copier

> Analyse ces 3 produits pour la France : lampe LED de bureau, gourde pliable, support de téléphone pour voiture.

> Je vends 39,90 €, le produit me coûte 9 €, la livraison 3 €, il vient de Chine et je paie 10 € de pub par vente. Est-ce rentable ?

> Qui vend déjà des gourdes pliables en France et comment me démarquer ?

Active la recherche web pour de meilleurs résultats.

## À savoir

- Ces skills aident à décider. Ils ne garantissent aucune vente ni aucun revenu.
- Vérifie les chiffres importants avant de dépenser.
- Les règles de TVA et de douane changent. Ceci n'est pas un conseil juridique ou comptable.
