import requests
from bs4 import BeautifulSoup

response = requests.get('https://python.org')
b=BeautifulSoup(response.text,"html.parser")

# Extract all headlines
head_lines=b.find_all("h2")
for l in head_lines:
    print(l.text.title())