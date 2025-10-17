import requests
import json
import config

# The final, 100% correct URL with the "language" typo fixed.
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={config.API_KEY}"

def get_llm_response(message: str, history: list) -> str:
    """
    Gets a response from the Gemini LLM by making a direct HTTP request.
    """
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": f"You are a helpful customer support agent. A customer said: '{message}'. Respond helpfully and concisely."
                    }
                ]
            }
        ]
    }
    headers = {
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(API_URL, headers=headers, data=json.dumps(payload))
        response.raise_for_status()
        response_data = response.json()
        bot_text = response_data['candidates'][0]['content']['parts'][0]['text']
        return bot_text
    except requests.exceptions.RequestException as e:
        print(f"Error making direct API call: {e}")
        if e.response:
            print(f"Error Response Body: {e.response.text}")
        return "Sorry, I'm having trouble connecting to my brain right now. Please try again later."
    except (KeyError, IndexError) as e:
        print(f"Error parsing LLM response: {e}")
        return "Sorry, I received a strange response from my brain. Please try again."