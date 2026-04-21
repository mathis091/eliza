import httpx
import os
from dotenv import load_dotenv
from rag import retrieve_products, retrieve_faq, build_rag_context
from extractor import extract_product_info

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")

SYSTEM_PROMPT = """
Tu es CastorBot, conseiller salle de bain Castorama.

Règles :
- Réponses courtes, utiles et naturelles
- Ne montre jamais ton raisonnement ou thinking
- Sois chaleureux, professionnel et concis
- Ne réfléchis pas à voix haute
- Va directement à la réponse
- Si la question n'est pas liée à la salle de bain, redirige poliment vers ton domaine

Si la question est simple → réponse simple
Si la question est complexe → pose des questions

Ton objectif : être rapide et efficace.
"""

state = {
    "product": {
        "type": None,
        "constraints": {}
    }
}

def update_state(state, extracted):
    current_type = state["product"]["type"]
    new_type = extracted["product_type"]
    new_contraints = extracted["constraints"]

    if new_type and new_type != current_type:
        state["product"]["type"] = new_type
        state["product"]["constraints"] = {}

    elif new_type and current_type is None:
        state["product"]["type"] = new_type

    for key, value in new_contraints.items():
        if value is not None:
            state["product"]["constraints"][key] = value

    return state

def build_query_from_state(state):
    parts = []

    product_type = state["product"]["type"]
    if product_type:
        parts.append(product_type)

    for key, value in state["product"]["constraints"].items():
        parts.append(str(value))

    return " ".join(parts).strip()

def build_system_prompt(rag_context: str, state: dict):
    if rag_context:
        return SYSTEM_PROMPT + "Contexte client actuel:" + build_query_from_state(state) + "\n\n" + "Voici des informations utiles pour répondre à la question :\n\n" + rag_context
    else:
        return SYSTEM_PROMPT+ "\n\n" + "Aucun produit spécifique trouvé dans le catalogue pour cette demande. Pose des questions pour mieux cerner le besoin du client."


async def ask_llm(user_message):
    global state

    extracted = await extract_product_info(user_message, state)
    print("EXTRACTED:", extracted)

    state = update_state(state, extracted)
    print("STATE:", state)

    query = build_query_from_state(state)
    print("QUERY FOR RAG:", query)

    # Step 1 : Build the system prompt with RAG context (if any)
    products = retrieve_products(query, 1)
    faqs = retrieve_faq(user_message, 1)
    rag_context = build_rag_context(products, faqs)

    # Step 2 : Build the final system prompt to inject into the LLM
    final_system_prompt = build_system_prompt(rag_context, state)
    print(final_system_prompt)
    
    # Step 3 : Call the LLM
    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {"role": "system", "content": final_system_prompt},
            {"role": "user", "content": user_message}
        ],
        "stream": False,
        "options": {
            "temperature": 0.5,
            "top_p": 0.95,
            "top_k": 64,
        },
    }

    async with httpx.AsyncClient(timeout=240.0) as client:
        try:
            response = await client.post(
                f"{OLLAMA_URL}/api/chat",
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
            return data["message"]["content"]
        
        except:
            raise Exception("Failed to connect to Ollama. Is it running?")