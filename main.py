import requests

api_key=""
url= "https://dictionary.yandex.net/api/v1/dicservice.json/lookup?key=API-ключ&lang=en-ru&text=time"
param={"key": api_key,
       'lang': 'ru-en',
       'text':'питон'}
response=requests.get(url,params=param)
print(response.json()['def'][0]['tr'][0]['text'])