# requests (ou httpx) --- BaeutifulSoup sont des Bibliothèque pour le scrapping

# Biliothèque plus avancés Scrapy permet d'automatiser facilement les tâches

### requests --> Effectuer une requête HTTP pour recuperer le HTML

### BeautifulSoup --> est parser Permet d'analyser le HTML naviguer dans le DOM

## Brightdata

-- pour le scrapping licite c'est une entreprise

============================================================
url : https://books.toscrape.com/

============================================================

# parser de beautifulSoup

- permet d'analyser les données
- nous avons trois type de parser
- lxml-xml --> pour analyser les données sous forme de Xml
- html.parser --> très strict rapide qui permet d'analyser du html
- html5lib externe lent mais tolerant aux erreurs

# Methodes

    - get
    - status_code
    - prettify() très interèssant au niveau du formatage
    - find retourne un seul element
    - find_all retourne une liste d'elements
    - pour une question de retrocompatibilité nous avons les anciennes nomenclature (findAll)
    - select
