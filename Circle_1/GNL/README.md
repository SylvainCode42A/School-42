*Ce projet a été créé dans le cadre du programme 42 par slidriss.*

# get_next_line

Ce projet a été créé dans le cadre du programme 42 par slidriss.

---

## Description

Le projet **get_next_line** consiste à créer une fonction capable de lire une ligne depuis un descripteur de fichier, **une ligne à la fois**, à chaque appel.

L’objectif est de comprendre et de gérer les lectures partielles, les retours à la ligne (\n), ainsi que la persistance des données entre plusieurs appels, tout en respectant les contraintes imposées par le sujet.

Ce projet permet de renforcer la compréhension :
- de la gestion mémoire dynamique,
- des chaînes de caractères en C,
- de la lecture sécurisée depuis un descripteur de fichier,
- de la structuration d’un programme modulaire.

---

## Compilation

Le projet se compile avec gcc ou un Makefile. Par exemple :
gcc -Wall -Wextra -Werror -D BUFFER_SIZE=42 get_next_line.c get_next_line_utils.c main.c -o gnl

---

## Utilisation

Exemple d’utilisation :
#include "get_next_line.h"
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
int fd;
char *line;

fd = open("fichier.txt", O_RDONLY);
if (fd == -1)
return 1;

while ((line = get_next_line(fd)) != NULL)
{
printf("%s", line);
free(line);
}
close(fd);
return 0;
}

Compilation :
gcc main.c get_next_line.c get_next_line_utils.c -D BUFFER_SIZE=42 -o gnl

---

## Fonctionnalités

La fonction get_next_line :
- Lit une ligne complète terminée par \n si elle existe.
- Retourne la dernière ligne si le fichier ne se termine pas par un \n.
- Retourne NULL si la fin du fichier est atteinte ou en cas d’erreur.
- Alloue dynamiquement la mémoire pour chaque ligne, à libérer par l’utilisateur.
- Gère les fichiers de taille arbitraire et les lectures partielles.

---

## Algorithme

1. Vérifie si une partie de la ligne est déjà stockée dans left.
2. Lit depuis le descripteur de fichier par blocs de BUFFER_SIZE.
3. Cherche un retour à la ligne (\n) dans le buffer.
4. Si trouvé, découpe la ligne et stocke le reste dans left pour l’appel suivant.
5. Concatène les blocs lus avec la ligne existante via ft_strjoin.
6. Retourne la ligne complète.

Les fonctions utilitaires ft_strlen, ft_strchr, ft_strdup, ft_substr et ft_strjoin sont utilisées pour :
- Manipuler les chaînes de caractères.
- Gérer correctement la mémoire.
- Respecter la norme 42.

---

## Fonctions autorisées

- read
- malloc
- free
- write (optionnel pour le debug)

---

## Tests

1. Crée différents fichiers textes avec plusieurs lignes, lignes vides et fichiers très longs.
2. Compile avec différentes valeurs de BUFFER_SIZE.
3. Vérifie que get_next_line retourne correctement chaque ligne.
4. Utilise valgrind pour vérifier qu’il n’y a aucune fuite mémoire : valgrind --leak-check=full ./gnl

---

## Ressources

- Manuel Linux : man 3 read
- Documentation C sur les chaînes et la mémoire
- C Reference (cppreference.com) pour les types et fonctions de base

---

## Utilisation de l’IA

Des outils d’IA ont été utilisés uniquement pour comprendre le fonctionnement général de read et la gestion des buffers.
Aucun code n’a été généré ou copié directement depuis un outil d’IA pour ce projet.

---

## Auteur

Login 42 : slidriss