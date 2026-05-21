from flask import Flask, jsonify, request
from flask_cors import CORS
from database import init_db, get_product_by_barcode, get_inventory_by_barcode, get_all_products, get_all_stores
from ai_assistant import chat_with_ai, analyze_product_safety
from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

app = Flask(__name__)
CORS(app)

init_db()

def product_to_dict(p):
    return {
        "barcode": p[0],
        "name": p[1],
        "category": p[2],
        "brand": p[3],
        "price": p[4],
        "ingredients": p[5],
        "calories": p[6],
        "protein": p[7],
        "sugar": p[8],
        "fat": p[9],
        "nutrition_grade": p[10]
    }

@app.route("/api/product/<barcode>", methods=["GET"])
def get_product(barcode):
    product = get_product_by_barcode(barcode)
    if not product:
        return jsonify({"error": "Product not found"}), 404

    inventory = get_inventory_by_barcode(barcode)
    store_locations = []
    for i in inventory:
        store_locations.append({
            "store_name": i[0],
            "address": i[1],
            "city": i[2],
            "phone": i[3],
            "aisle": i[4],
            "row": i[5],
            "stock": i[6]
        })

    safety = analyze_product_safety(product)

    return jsonify({
        "product": product_to_dict(product),
        "store_locations": store_locations,
        "safety_analysis": safety
    })

@app.route("/api/products", methods=["GET"])
def get_products():
    products = get_all_products()
    return jsonify([product_to_dict(p) for p in products])

@app.route("/api/stores", methods=["GET"])
def get_stores():
    stores = get_all_stores()
    result = []
    for s in stores:
        result.append({
            "id": s[0],
            "name": s[1],
            "address": s[2],
            "city": s[3],
            "phone": s[4]
        })
    return jsonify(result)

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    products = get_all_products()
    stores = get_all_stores()
    reply = chat_with_ai(user_message, products, stores)
    return jsonify({"reply": reply})

@app.route("/api/analyze-image", methods=["POST"])
def analyze_image():
    data = request.json
    image_base64 = data.get("image", "")
    if not image_base64:
        return jsonify({"error": "No image provided"}), 400

    products = get_all_products()
    product_names = "\n".join([f"Barcode: {p[0]} | Name: {p[1]} | Brand: {p[3]}" for p in products])

    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    prompt = f"""Look at this product image carefully. Match it to one of these products:

{product_names}

Respond with ONLY this JSON, nothing else:
{{"barcode": "<matching barcode>", "name": "<product name>"}}

If you cannot identify it:
{{"barcode": null, "message": "Could not identify product. Please enter barcode manually."}}"""

    response = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    },
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            }
        ],
        max_tokens=150,
        temperature=0.1
    )

    try:
        result = json.loads(response.choices[0].message.content.strip())
    except:
        result = {"barcode": None, "message": "Could not identify product. Please enter barcode manually."}

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=5000)