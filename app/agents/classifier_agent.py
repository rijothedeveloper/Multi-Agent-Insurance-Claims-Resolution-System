from openai import OpenAI
import os


client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def classify_claim(description):

    prompt = f"""
    Classify this insurance claim.

    Categories:
    - auto
    - property
    - health

    Claim:
    {description}

    Return ONLY category name.
    """

    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content.strip()