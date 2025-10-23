import requests

from config import API_KEY

while True:
    city = input("Enter a city (or type 'stop' to exit): ").strip()
    if city.lower() == "stop":
        print("Goodbye!")
        break
    
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        print(f"Could not find weather for '{city}'. Please try again.")
        continue
        
    temp = data['main']['temp'] 
    feels_like = data['main']['feels_like']
    humidity = data['main']['humidity'] 
    description = data['weather'][0]['description']
    city_name = data['name']
    country_name = data['sys']['country']
    location = f"{city_name}, {country_name}"
        
    print(f"Weather in {location}: {temp:.0f}°C")
    print(f"Feels like {feels_like:.0f}°C, {description.capitalize()}, Humidity: {humidity}%")
    print("-" * 50)
    print()