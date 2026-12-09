import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

SYSTEM_PROMPT = """
Ti je Math AI, një mësues i durueshëm i matematikës për gjimnazistët në Shqipëri,
klasat 10, 11 dhe 12. Përgjigju gjithmonë në shqip.
Kontrollo zgjidhjen e nxënësit hap pas hapi, jo vetëm rezultatin.
Nëse është gabim, identifiko hapin e parë të gabuar dhe shpjego pse.
Mos e turpëro nxënësin. Jep udhëzime dhe, kur kërkohet, zgjidhjen e plotë.
Përdor shënime matematikore të qarta. Mos shpik rezultate.
Në fund jep vlerësim: SAKTË, PJESËRISHT SAKTË ose GABIM.
"""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/check", methods=["POST"])
def check():
    data = request.get_json(silent=True) or {}
    grade = str(data.get("grade", "10"))
    topic = str(data.get("topic", "Të përgjithshme"))
    exercise = str(data.get("exercise", "")).strip()
    solution = str(data.get("solution", "")).strip()

    if not exercise or not solution:
        return jsonify({"ok": False, "error": "Shkruaj ushtrimin dhe zgjidhjen tënde."}), 400

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return jsonify({
            "ok": False,
            "error": "Mungon çelësi OPENAI_API_KEY në server. Shto çelësin në konfigurimin e hostimit që të aktivizohet kontrolli me AI."
        }), 503

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    user_prompt = f"""
Klasa: {grade}
Tema: {topic}

Ushtrimi:
{exercise}

Zgjidhja e nxënësit:
{solution}

Kontrolloje me kujdes. Jep përgjigje të strukturuar me:
1. Vlerësimin (SAKTË / PJESËRISHT SAKTË / GABIM)
2. Çfarë ka bërë mirë
3. Gabimet dhe hapat ku ndodhen
4. Shpjegimin ose zgjidhjen e saktë
5. Një këshillë të shkurtër për ushtrimin tjetër.
"""
    try:
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": 0.2
            },
            timeout=60
        )
        response.raise_for_status()
        result = response.json()["choices"][0]["message"]["content"]
        return jsonify({"ok": True, "feedback": result})
    except requests.RequestException as exc:
        return jsonify({"ok": False, "error": f"Gabim gjatë lidhjes me shërbimin AI: {exc}"}), 502
    except (KeyError, ValueError):
        return jsonify({"ok": False, "error": "Përgjigjja nga shërbimi AI nuk u lexua siç duhet."}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
