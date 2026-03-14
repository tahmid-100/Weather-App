from dotenv import load_dotenv
import os
import httpx
import asyncio
import sys
from groq import Groq


load_dotenv()

api_key = os.getenv("API_KEY")
if not api_key:
    raise ValueError("No API key found!")

url = "https://api.openweathermap.org/data/2.5/weather"


def get_ai_advice(city, temp, humidity, condition):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",        
            
        messages=[
            {
                "role": "user",
                "content": f"City: {city}, Temp: {temp}°C, "
                           f"Humidity: {humidity}%, "
                           f"Condition: {condition}. "
                           f"Give 2-3 line practical weather advice in Bangla."
            }
        ],
        max_tokens=200
    )
    return response.choices[0].message.content

async def get_weather(city: str):
    params = {"appid": api_key, "q": city, "units": "metric"}
    
    try:
        async with httpx.AsyncClient() as client:
            r = await client.get(url, params=params, timeout=10)
            r.raise_for_status()
            data = r.json()
            
            temp      = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity  = data["main"]["humidity"]
            condition = data["weather"][0]["description"]
            
            # Weather info আগে
            print(f"\nCity      : {city}")
            print(f"Temp      : {temp}°C")
            print(f"Feels like: {feels_like}°C")
            print(f"Humidity  : {humidity}%")
            print(f"Condition : {condition}")
            
            # তারপর AI advice — একবারই call
            print(f"\nAI Advice : ", end="")
            advice = get_ai_advice(city, temp, humidity, condition)
            print(advice)

    except httpx.ConnectError:
        print("Internet নেই!")
    except httpx.TimeoutException:
        print("Timeout!")
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            print(f"'{city}' নামে কোনো city পাওয়া যায়নি!")
        else:
            print(f"HTTP Error: {e.response.status_code}")
    except KeyError:
        print("Unexpected response format!")

city = sys.argv[1]
asyncio.run(get_weather(city))
