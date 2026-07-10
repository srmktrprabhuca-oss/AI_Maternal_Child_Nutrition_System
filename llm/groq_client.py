from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL

client = Groq(api_key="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")


def ask_groq(prompt):

    response = client.chat.completions.create(

        model=GROQ_MODEL,

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3

    )

    return response.choices[0].message.content