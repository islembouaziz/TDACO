# TD — Optimisation par colonie de fourmis (ACO)

Ce projet présente deux applications de l’algorithme d’optimisation par colonie de fourmis (*Ant Colony Optimization*, ACO) :

1. le problème du voyageur de commerce (TSP) sur quatre villes ;
2. le problème du sac à dos 0/1, appliqué à la sélection de modules sous une limite d’heures.

Les calculs et les résultats sont affichés dans la console.



## Exécution

Depuis le dossier du projet, lancer :

```bash
python tdaco.py
```

Le programme utilise une graine aléatoire fixe (`seed=42`) pour rendre les exécutions reproductibles.

## Exercice 1 — Voyageur de commerce

Le programme cherche un circuit passant une fois par chacune des villes A, B, C et D, puis revenant à la ville de départ.

| Arête | Distance |
|---|---:|
| A–B | 6 |
| A–C | 5 |
| A–D | 8 |
| B–C | 4 |
| B–D | 4 |
| C–D | 5 |

L’heuristique est `η(i,j) = 1 / d(i,j)`. À chaque déplacement, la probabilité de choisir une ville non visitée est proportionnelle à `τ(i,j)^α × η(i,j)^β`. Après chaque itération, les phéromones s’évaporent selon `ρ` et les fourmis déposent une quantité `Q / L` sur les arêtes de leur circuit, où `L` est sa longueur.

Quatre fourmis effectuent deux itérations pour chacune des configurations suivantes :

| Configuration | α | β | τ₀ | Q | ρ |
|---|---:|---:|---:|---:|---:|
| (a) | 1 | 1 | 1 | 20 | 0,001 |
| (b) | 1 | 5 | 1 | 20 | 0,01 |
| (c) | 5 | 1 | 1 | 20 | 0,1 |

Pour les trois configurations, le meilleur circuit trouvé est `A-C-D-B-A`, de longueur `20`.

## Exercice 2 — Sac à dos 0/1

Chaque module possède une valeur en crédits et un coût en heures. Le but est de choisir des modules sans dépasser la capacité de `50` heures et en maximisant le total de crédits.

| Module | Crédits | Heures |
|---:|---:|---:|
| 1 | 8 | 24 |
| 2 | 5 | 20 |
| 3 | 2 | 30 |
| 4 | 7 | 40 |
| 5 | 4 | 12 |

L’heuristique entre deux modules est calculée à partir de leurs ratios heures/crédits :

`d(i,j) = |hᵢ/cᵢ − hⱼ/cⱼ| + 1`, puis `η(i,j) = 1 / d(i,j)`.

Les fourmis ne peuvent sélectionner que des modules qui respectent encore la capacité disponible. L’exécution utilise `α=2`, `β=2`, `τ₀=2`, `Q=1`, `ρ=0,1`, dix fourmis et vingt itérations. Le script affiche également les probabilités de transition depuis le module 1 et le calcul du dépôt de phéromones pour la solution partielle `{1,2}`.

### Résultat de référence

La meilleure sélection est constituée des modules **1 et 2** :

- **13 crédits**
- **44 heures sur 50**

Le programme vérifie le résultat par énumération exhaustive des `2⁵ = 32` sélections possibles.

## Fichier du projet

- [`tdaco.py`](tdaco.py) — paramètres, algorithmes et affichage des résultats des deux exercices.
