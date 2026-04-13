import requests

# Récupérer tous les posts

response = requests.get('https://jsonplaceholder.typicode.com/posts')
if response.status_code == 200 :
    response = response.json()
    print(f"{len(response)} posts récuperés\n")

    for i in response :
        print(f"*** POST {i['id']} ***")
        print(f"Titre : {i['title']}\n")

else :
    response.raise_for_status()

# Récupérer un post spécifique

response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
if response.status_code == 200 :
    response = response.json()
    print(f"*** POST {response['id']} ***\n")
    print(f"Titre : {response['title']}")
    print(f"Contenu : \n{response['body']}")
else :
    response.raise_for_status()

# Créer un post

response = requests.post("https://jsonplaceholder.typicode.com/posts",
                        json = {
                            'title' : "Mon premier post",
                            'userId' : 1,
                            'body' : "Simple contenu "
                        },
                        headers = {
                            'Content-type': 'application/json; charset=UTF-8',
                        } 
                        )

if response.status_code == 200 or response.status_code == 201 : 
    response = response.json()
    print(f"Nouveau post : {response}")
else :
    response.raise_for_status()


# Modifier un post

response = requests.patch("https://jsonplaceholder.typicode.com/posts/1", json={'title' : 'Modification du titre'}, headers = {
    'Content-type': 'application/json; charset=UTF-8',
  })

if response.status_code == 200  : 
    response = response.json()
    print(f"Post modifié : {response}")
else :
   response.raise_for_status()

# Supprimer un post

response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
if response.status_code == 200  : 
    print(f"Post supprimé")
else :
   response.raise_for_status()

# Gestion d'erreur

response = requests.get("https://jsonplaceholder.typicode.com/posts/99999")
if response.status_code == 200 :
    print(f"Post : {response.json()}")
else :
    response.raise_for_status()

# Géneral pattern avec gestion d'erreur

try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=5)
    response.raise_for_status()
    data  = response.json()
except requests.exceptions.ConnectionError as e :
    print(f"Erreur de connection : {e}")
except requests.exceptions.HTTPError as e :
    print(f'Erreur HTTP : {e}')
except requests.exceptions.Timeout as e :
    print(f"Timeout dépassé {e}")
