# Weather App

A simple command-line weather application built with Python. It allows users to retrieve the current temperature of a location by searching either by city name or ZIP code using the OpenWeather API.

## Prerequisites

Before running the project, make sure you have:

- Python 3.10 or newer installed
- The `requests` library installed

To check your Python version:

```bash
python --version
```

To install the required dependency:

```bash
pip install requests
```

You will also need a free API key from OpenWeather.

Replace the following line in the script with your own API key:

```python
api_key = "YOUR_API_KEY"
```

## How to run the script

### Run the application

```bash
python weather_app.py
```

## Screenshot showing the sample use of the script

### Search by City Name

![Weather App - City Search](resources/city.png)

### Search by ZIP Code

![Weather App - ZIP Search](resources/zip_code.png)


## Features

- Search weather by city name
- Search weather by ZIP code
- Display current temperature in Celsius
- Display city and country information
- Handle invalid city names
- Handle invalid ZIP codes
- Simple command-line interface

## Example Output

```text
How do you want to search the Weather?
1 - City Name
2 - Zip Code
Option: 1
Name of the city: London

The Weather in London, GB is 18.4˚C
```

### ZIP Code Search

```text
How do you want to search the Weather?
1 - City Name
2 - Zip Code
Option: 2
Zip code, Country: 90210,US

The Weather in Beverly Hills, US is 24.7˚C
```

## Technologies Used

- Python
- Requests
- OpenWeather API

## Author

**Jorge Valdez**

GitHub: [jorgevldzs](https://github.com/jorgevldzs)