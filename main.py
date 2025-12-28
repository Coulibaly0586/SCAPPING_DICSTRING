import requests
from bs4 import BeautifulSoup
from pprint import pprint

url = "https://books.toscrape.com/"

response = requests.get(url)

# soup = BeautifulSoup(response.text, 'html.parser')

# enregistrer le contenu de la page télécgarger en local

with open("index.html", 'w') as f:
  f.write(response.text)

# mode lescture de mon fichier pour ensuite l'utiliser dans mon code
with open("index.html", 'r') as f:
  html = f.read()

soup = BeautifulSoup(html, 'html.parser')
aside = soup.find('div', class_="side_categories")
categories_div = aside.find("ul").find("li").find("ul")

categories = [child.text.strip() for child in categories_div.children if child.name ]
# pprint(categories)

# recuper toutes les images du site
images = soup.find("section").find_all("img")

#for image in images:
  #print(image["src"])



# RECUPERER LE TITRE DE TOUS LES ARTICLES
articles = soup.find_all('article', class_="product_pod")
for article in articles:
  links = article.find('a', title=True)
  print(links['title'])






















# aside = soup.find("aside")
# category = aside.find_all("li")

# for category in category.children:
#   if category.name:
#     print(category.text.strip())