*Ce projet a été créé dans le cadre du programme 42 par slidriss et almarsau.*

# Push_swap

Ce projet a été créé dans le cadre du cursus 42 par Sylvain Lidrissi et Alexis Marseau.

---

## Description

Push_swap est un projet d’algorithmique visant à trier une liste d’entiers à l’aide de deux piles et d’un ensemble limité d’opérations (`sa`, `sb`, `ss`, `pa`, `pb`, `ra`, `rb`, `rr`, `rra`, `rrb`, `rrr`).  
L’objectif est de produire le plus petit nombre possible d’opérations pour trier correctement la pile A.  
Le projet inclut plusieurs stratégies de tri et un algorithme adaptatif capable de choisir automatiquement la meilleure méthode selon le désordre initial de la pile.

---

## Instructions

### Compilation

```bash
make
```

Cette commande génère l’exécutable `push_swap`.  
Le Makefile respecte les règles de compilation avec les flags `-Wall -Wextra -Werror`.

### Exécution

```bash
./push_swap [--simple|--medium|--complex|--adaptive] <liste d'entiers>
```

- `<liste d'entiers>` : les entiers à trier (le premier argument correspond au sommet de la pile A).  
- Options de stratégie :
  - `--simple` : force l’utilisation de l’algorithme O(n²).  
    _Remarque : par défaut, le mode simple s’active automatiquement uniquement si la pile contient 5 éléments ou moins._
  - `--medium` : force l’utilisation de l’algorithme O(n√n).
  - `--complex` : force l’utilisation de l’algorithme O(n log n).
  - `--adaptive` : sélection automatique selon le désordre (mode Medium ou Complex).

---

## Exemples d’utilisation

### Mode Simple (O(n²))

```bash
./push_swap --simple 5 4 3 2 1
```

Sortie attendue (opérations possibles) :

```
rra
pb
rra
pb
sa
rra
pa
pa
```

### Mode Complexe (O(n log n))

```bash
./push_swap --complex 5 4 3 2 1
```

Sortie attendue (exemple) :

```
complexra
pb
ra
pb
ra
pa
pa
pb
ra
pb
ra
pb
pa
pa
pa
ra
ra
pb
pb
pb
pa
pa
pa
```

### Mode Adaptatif

```bash
./push_swap --adaptive 2 1 3 4 5
```

Sortie attendue :

```
ra
pb
rra
pb
pa
pa
```

---

## Algorithmes et justification

### Simple (O(n²))

- Tri par insertion adapté à la pile.
- Convient pour les petites listes (≤ 5 éléments) ou désordre élevé.
- Mode simple s’active automatiquement uniquement pour ≤ 5 éléments, sinon il doit être forcé avec `--simple`.

### Moyen (O(n√n))

- Tri par chunks ou partitions de la pile.
- Réduit le nombre de mouvements en triant par blocs.
- S’active automatiquement dans le mode adaptatif si le désordre initial est modéré.

### Complexe (O(n log n))

- Tri radix LSD utilisant les deux piles.
- Trie les entiers bit par bit pour une efficacité maximale.
- S’active automatiquement dans le mode adaptatif si le désordre initial est élevé.

### Adaptatif

- Mesure le désordre initial :
  - < 0.2 → stratégie O(n)
  - 0.2 ≤ désordre < 0.5 → stratégie O(n√n)
  - ≥ 0.5 → stratégie O(n log n)
- Sélection automatique de la stratégie optimale.

---

## Gestion des erreurs

Le programme renvoie `Error` sur `stderr` si :

- Entrées non entières.
- Valeurs hors limites d’un int 32 bits.
- Doublons.
- Instructions invalides (checker).

---

## Gestion de la structure et du benchmark

- Une liste de contrôle a été créée pour centraliser toutes les informations nécessaires à toutes les fonctions.
- Cette approche permet de passer un seul argument aux fonctions et de faciliter l’affichage du mode benchmark.
- La pile B reste non incluse dans la liste de contrôle, car elle est manipulée directement, ce qui n’a pas été jugé nécessaire pour le fonctionnement ou le benchmark.
- Le mode benchmark a été entièrement conçu et implémenté par Slidriss.
- Affiche le désordre, le nombre total d’opérations, le détail par type d’opération et la stratégie utilisée.

---

## Ressources

- Documentation C standard (`malloc`, `write`, `exit`).
- Tutoriels sur les tris : Insertion sort, Radix sort, tri par blocs.
- Intelligence artificielle utilisée pour : conception d’idées de tests, validation de logique algorithmique, vérification de certaines boucles et calcul du désordre.

---

## Contributions

Le projet a été réalisé à deux, avec une répartition précise et collaborative des tâches :

1. Répartition initiale des modes  
   - Slidriss : mode Complexe (O(n log n))  
   - Almarsau : mode Moyen (O(n√n))  
   - Vérification croisée du code de chacun pour cohérence et qualité.

2. Travail sur le mode Simple (O(n²))  
   - Conçu et implémenté à deux  
   - Almarsau : push et rotate  
   - Slidriss : reverse rotate et swap

3. Parsing et gestion de la liste  
   - Parsing des arguments en liste chaînée : travail collaboratif  
   - Gestion des erreurs : Slidriss

4. Liste de contrôle et bench  
   - Création d’une liste de contrôle pour centraliser toutes les informations et faciliter l’affichage du bench  
   - Bench complet conçu et testé par Slidriss

5. Tests et validation  
   - Tests unitaires et tests fonctionnels réalisés à deux, pour vérifier toutes les stratégies et l’adaptation automatique.

Cette répartition montre un travail collaboratif réel, chaque membre ayant contribué activement à la conception, l’implémentation et la validation de toutes les parties du projet.