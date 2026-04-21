from urllib import response
import httpx
import json
import os

OLLAMA_URL = os.getenv("OLLAMA_URL")

OLLAMA_EXTRACT_MODEL = os.getenv("OLLAMA_EXTRACT_MODEL")


async def extract_product_info(user_message: str, state: dict = None):

    prompt = f"""
You are an information extraction system.

Your job is to extract structured product search data from the CURRENT user message,
while reading PREVIOUS STATE only as context.

IMPORTANT:
- Do NOT merge old constraints into output.
- Output only information explicitly present in the current user message.
- If product changes, old constraints must not appear in output.

---
PREVIOUS STATE:
{json.dumps(state or {"product_type": None, "constraints": {}}, ensure_ascii=False)}

---
USER MESSAGE:
"{user_message}"

---
RULES:

1) product_type:
- If user clearly mentions a product type, set it.
- If user does not mention any product type, keep previous product_type.
- If no previous product_type exists and none is mentioned, return null.

2) constraints:
- Return only constraints found in CURRENT message.
- Never copy constraints from previous state unless explicitly repeated by user.
- If user corrects a value (ex: "finalement blanc"), return only corrected key/value.

3) product switch behavior:
- If current message indicates a new product_type different from previous, output constraints only from current message.
- Never keep old-product constraints after a product switch.

4) unknown/unclear:
- Do not invent values.
- Use empty constraints object when nothing is extractable.

---
OUTPUT FORMAT (STRICT JSON ONLY):

{{
  "product_type": string or null,
  "constraints": {{
    "width": string (optional),
    "height": string (optional),
    "color": string (optional),
    "style": string (optional),
    "shape": string (optional)
  }}
}}

---
EXAMPLES:

Previous: {{"product_type":"paroi de douche","constraints":{{"style":"italienne","width":"120 cm"}}}}
Message: "miroir noir"
Output: {{"product_type":"miroir","constraints":{{"color":"noir"}}}}

Previous: {{"product_type":"miroir","constraints":{{"color":"noir"}}}}
Message: "finalement blanc"
Output: {{"product_type":"miroir","constraints":{{"color":"blanc"}}}}

Previous: {{"product_type":"paroi de douche","constraints":{{"style":"italienne"}}}}
Message: "2m"
Output: {{"product_type":"paroi de douche","constraints":{{"height":"2m"}}}}

Previous: null
Message: "bonjour"
Output: {{"product_type":null,"constraints":{{}}}}

---
JSON:
"""

    payload = {
        "model": OLLAMA_EXTRACT_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "options": {"temperature": 0, "num_predict": 1000},
        # "stop": ["\n\n", "```"],
    }

    async with httpx.AsyncClient(timeout=150.0) as client:
        response = await client.post(f"{OLLAMA_URL}/api/chat", json=payload)
        data = response.json()
        print(f"Status Code: {response.status_code}")
        print(f"Raw Data: {data}")

        try:
            content = data["message"]["content"].strip()
            print("Original extracted content:", content)
            if content.startswith("```"):
                content = content.replace("```json", "").replace("```", "").strip()

            print("Raw extracted content:", content)
            return json.loads(content)
        except Exception as e:
            print(f"Erreur de parsing : {e}")
            print(
                "Failed to extract product info, returning empty context. Response content:",
                data["message"]["content"],
            )
            return {"product_type": None, "constraints": {}}
