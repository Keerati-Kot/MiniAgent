import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")


#a simple function to demonstrate the usage of the OpenRouter API
if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY environment variable is not set.")


#create an OpenAI client with the OpenRouter API base URL and the API key
client = OpenAI(
   base_url="https://openrouter.ai/api/v1",
   api_key=api_key,
)


#the main function that sends a request to the OpenRouter API and prints the response
response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": "Write a short poem about the beauty of nature.",
        }
    ],
)

chat_response = response.choices[0].message.content
print("Chat Response:", chat_response)
