import requests

r=requests.get("https://imgs.xkcd.com/comics/sea_level.png")

with open('sea_level.png','wb') as f:
    f.write(r.content)
