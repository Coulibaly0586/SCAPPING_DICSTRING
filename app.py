import requests
from bs4 import BeautifulSoup

BASE_URL = 'https://books.toscrape.com/index.html'




def main():
  response = requests.get(BASE_URL)
  soup = BeautifulSoup(response.text, 'html.parser')
  categories = soup.find("ul", class_="nav nav-list").find_all("a")
  categories = [category["href"] for category in categories[1:]]

  print(categories)




if __name__ == '__main__':
  main()