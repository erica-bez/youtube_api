import requests

from decouple import config

API_KEY = config('YOUTUBE_KEY')

url = "https://www.googleapis.com/youtube/v3/search"

parametros = {
    "part": "snippet",
    "q": "maquiagem",
    "type": "video",
    "maxResults": 10,
    "key": API_KEY
}

resposta = requests.get(url, params=parametros)

dados = resposta.json()

for video in dados["items"]:
    titulo = video["snippet"]["title"]
    canal = video["snippet"]["channelTitle"]
    print(f"📺 {titulo}")
    print(f"🎤 Canal: {canal}")
    print("-" * 40)
