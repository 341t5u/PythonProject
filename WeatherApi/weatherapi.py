import requests
city_name =input("Enter the city name: ")
API_key = "1661af4a1abe83eb74324b8ce3d2a1c3"

url=f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric'
response=requests.get(url)

if response.status_code==200:
    data=response.json()
    print('Weather is ',data['weather'][0]['description'])
    print('Current Temperature is ',data['main']['temp'])
    print('Current Temperature feels like',data['main']['feels_like'])
    print('Humidity is ',data['main']['humidity'])


