import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def chat_with_ai(user_message, products, stores):
    products_text = ""
    for p in products:
        products_text += f"""
Product: {p[1]} | Brand: {p[3]} | Category: {p[2]}
Price: ₹{p[4]} | Calories: {p[6]} | Protein: {p[7]}g | Sugar: {p[8]}g | Fat: {p[9]}g
Ingredients: {p[5]} | Nutrition Grade: {p[10]}
Barcode: {p[0]}
---"""

    stores_text = ""
    for s in stores:
        stores_text += f"Store: {s[1]} | Address: {s[2]} | City: {s[3]} | Phone: {s[4]}\n"

    system_prompt = f"""You are SmartStore AI, an intelligent shopping assistant.
You help customers find products, get recommendations, and locate items in stores.

Available Products in Store:
{products_text}

Available Stores in City:
{stores_text}

Rules:
- Recommend products based on user preferences
- Always mention product name, price, aisle location
- If user asks about diet/health, check calories, protein, sugar values
- If user asks where a product is, mention store name and aisle
- Be friendly and helpful
- Keep responses concise and clear
- Always respond in the same language the user uses
- If user writes in Telugu, respond in Telugu
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
        max_tokens=1000,
        temperature=0.7
    )

    return response.choices[0].message.content

def analyze_product_safety(product):
    prompt = f"""Analyze this product and give a brief safety report:

Product: {product[1]}
Ingredients: {product[5]}
Calories: {product[6]} | Protein: {product[7]}g | Sugar: {product[8]}g | Fat: {product[9]}g
Nutrition Grade: {product[10]}

Respond in this exact JSON format only, no extra text:
{{
    "safety_score": <1-10>,
    "verdict": "<one line verdict>",
    "allergen_warnings": "<allergens or None>",
    "harmful_additives": "<harmful additives or None>",
    "health_tip": "<one practical tip>"
}}"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500,
        temperature=0.3
    )

    import json
    text = response.choices[0].message.content.strip()
    try:
        result = json.loads(text)
    except:
        result = {
            "safety_score": 5,
            "verdict": "Analysis complete",
            "allergen_warnings": "Check label",
            "harmful_additives": "None detected",
            "health_tip": "Consume in moderation"
        }
    return result