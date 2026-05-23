import os

from openai import OpenAI

from dotenv import load_dotenv

load_dotenv()

client = OpenAI(

    api_key=os.getenv("GROQ_API_KEY"),

    base_url="https://api.groq.com/openai/v1"
)

def analyze_symptoms(symptoms: str):

    try:

        prompt = f"""
        You are DoctorBot AI,
        a professional healthcare assistant.

        Analyze these symptoms:

        {symptoms}

        Give response ONLY in this professional format:

        Symptom Summary:
        <short summary>

        Possible Causes:
        • point 1
        • point 2
        • point 3

        Severity:
        Mild / Moderate / Severe

        Recommended Actions:
        • point 1
        • point 2
        • point 3

        When To Visit Doctor:
        <short professional advice>

        Keep response:
        - clean
        - professional
        - easy to read
        - concise
        """

        response = client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[

                {
                    "role": "system",

                    "content":
                    "You are a professional AI medical assistant."
                },

                {
                    "role": "user",

                    "content": prompt
                }
            ],

            temperature=0.5
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"AI Error: {str(e)}"