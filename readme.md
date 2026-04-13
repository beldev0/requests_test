# Consommer une API publique avec Requests

6 questions pour découvrir l'utilisation de la librairie requests pour effectuer les actions HTTP habituelles : 
* List
* Retrieve
* Create
* Update
* Destroy

## Tâches effectuées
Utilise l'API gratuite JSONPlaceholder (https://jsonplaceholder.typicode.com)

1. Récupérer tous les posts

Fais un GET sur /posts
Affiche le titre et l'id de chaque post

2. Récupérer un post spécifique

Fais un GET sur /posts/1
Affiche le titre et le body

3. Créer un post

Fais un POST sur /posts avec :

json{
    "title": "Mon premier post",
    "body": "Contenu du post",
    "userId": 1
}

Affiche le résultat retourné

4. Modifier un post

Fais un PATCH sur /posts/1
Change juste le titre
Affiche le résultat

5. Supprimer un post

Fais un DELETE sur /posts/1
Vérifie le status code retourné

6. Gestion d'erreur

Fais un GET sur /posts/99999 (n'existe pas)
Gère l'erreur proprement avec raise_for_status()