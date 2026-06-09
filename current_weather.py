import requests
import sys

api_key = "YOUR_API_KEY"

def main():

    print("How do you want to search the Weather?")
    print("1 - City Name")
    print("2 - Zip Code")

    try: 
        option = int(input("Option: "))

        match option:
            case 1:
                city = input("Name of the city: ")

                country, temp = get_weather_by_name(city)

                print(show_weather(city, country, temp))
            case 2:
                zip_code = input("Zip code, Country: ")

                city, country, temp = get_weather_by_zip_code(zip_code)

                print(show_weather(city, country, temp))
            case _:
                sys.exit("Invalid option")

    except ValueError:
        sys.exit("Input a numeric value")

def get_weather_by_name(city):

    response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}")

    if response.status_code != 200:
        sys.exit("City not found")
    else:
        response = response.json()

        country = response["sys"]["country"]
        temp = response["main"]["temp"]

        return country, temp
    
def get_weather_by_zip_code(zip_code):

    response_city = requests.get(f"https://api.openweathermap.org/geo/1.0/zip?zip={zip_code}&appid={api_key}")

    if response_city.status_code != 200:
        sys.exit("Zip Code not found, maybe you forgot the country")
    else:
        response_city = response_city.json()

        city = response_city["name"]
        country = response_city["country"]
        lat = response_city["lat"]
        lon = response_city["lon"]

        response_weather = requests.get(f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&units=metric&appid={api_key}").json()

        temp = response_weather["main"]["temp"]
    
        return city, country, temp

def show_weather(city, country, temp):
    return f"\nThe Weather in {city}, {country} is {temp}˚C"

if __name__ == "__main__":
    main()