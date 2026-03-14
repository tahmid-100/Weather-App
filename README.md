# Weather App with AI Advice

A Python weather application that fetches current weather data and provides AI-powered weather advice in Bangla using OpenWeatherMap and Groq APIs.

## Features

- **Real-time Weather Data**: Fetches current weather information using OpenWeatherMap API
- **AI-Powered Advice**: Gets personalized weather advice from Groq API
- **Async Operations**: Uses asyncio for efficient asynchronous HTTP requests
- **Bangla Support**: Provides weather advice in Bengali language
- **Error Handling**: Comprehensive error handling for network issues and API errors

## Requirements

- Python 3.7+
- httpx
- groq
- python-dotenv

## Installation

1. Clone or download the project to your local machine:
   ```bash
   cd weather_app
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables by creating a `.env` file in the project root:
   ```
   API_KEY=your_openweathermap_api_key
   GROQ_API_KEY=your_groq_api_key
   ```

   **Note**: 
   - Get your OpenWeatherMap API key from [openweathermap.org](https://openweathermap.org/api)
   - Get your Groq API key from [console.groq.com](https://console.groq.com)

## Usage

Run the weather app by providing a city name:

```bash
python weather.py "New York"
```

### Example Output

```
City      : New York
Temp      : 15°C
Feels like: 12°C
Humidity  : 65%
Condition : partly cloudy

AI Advice : আবহাওয়া মৃদু শীতল, তাই উষ্ণ জ্যাকেট পরুন। বাইরে যাওয়ার সময় ছাতা রাখুন।
```

## Error Handling

The app handles the following errors gracefully:

| Error | Message |
|-------|---------|
| No Internet Connection | "Internet নেই!" |
| API Request Timeout | "Timeout!" |
| City Not Found | "'{city}' নামে কোনো city পাওয়া যায়নি!" |
| HTTP Errors | "HTTP Error: {status_code}" |
| Invalid API Response | "Unexpected response format!" |

## Environment Variables

| Variable | Description |
|----------|-------------|
| `API_KEY` | OpenWeatherMap API key (required) |
| `GROQ_API_KEY` | Groq API key for AI advice (required) |

## API Information

- **OpenWeatherMap**: Provides current weather data for any city worldwide
- **Groq**: Provides fast and efficient LLM inference for generating weather advice

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to fork, modify, and improve this project!
