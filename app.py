import os
import json
from config import INPUT_DIR, OUTPUT_DIR

def load_text(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Fails nav atrasts: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def save_text(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def generate_prompt(jd_text, cv_text):
    return (
        "## Darba apraksts\n"
        f"{jd_text}\n\n"
        "## Kandidāta CV\n"
        f"{cv_text}\n\n"
        "Lūdzu, novērtē, cik labi šis CV atbilst darba aprakstam. Atgriez rezultātu šādā JSON formātā:\n\n"
        "{\n"
        '  "match_score": 0-100,\n'
        '  "summary": "...",\n'
        '  "strengths": [...],\n'
        '  "missing_requirements": [...],\n'
        '  "verdict": "strong match | possible match | not a match"\n'
        "}"
    )

def mock_gemini_response(cv_text):
    if "Anna Kalniņa" in cv_text:
        return {
            "match_score": 92,
            "summary": "Anna Kalniņa ir ļoti piemērota amata prasībām – viņai ir pieredze IT projektu vadībā, Agile metodoloģijā un komandas vadībā.",
            "strengths": [
                "Agile un Scrum pieredze",
                "IT projektu vadība",
                "Komandas vadība",
                "Klientu komunikācija",
                "Budžeta plānošana"
            ],
            "missing_requirements": [],
            "verdict": "strong match"
        }
    elif "Jānis Ozols" in cv_text:
        return {
            "match_score": 45,
            "summary": "Jānim Ozolam ir pieredze projektu koordinēšanā un komunikācijā, taču trūkst IT un Agile zināšanu.",
            "strengths": [
                "Komunikācijas prasmes",
                "Komandas sadarbība",
                "Budžeta pārskatu sagatavošana"
            ],
            "missing_requirements": [
                "IT projektu vadība",
                "Agile vai Scrum metodoloģija",
                "Tehniskā izglītība"
            ],
            "verdict": "not a match"
        }
    elif "Elīna Bērziņa" in cv_text:
        return {
            "match_score": 68,
            "summary": "Elīnai Bērziņai ir spēcīga projektu vadības pieredze un Agile pamatzināšanas, taču trūkst IT konteksta.",
            "strengths": [
                "Projektu vadība",
                "Resursu plānošana",
                "Budžeta kontrole",
                "Klientu komunikācija",
                "Agile kursi"
            ],
            "missing_requirements": [
                "IT projektu vadība",
                "Tehniskā izglītība"
            ],
            "verdict": "possible match"
        }
    else:
        return {
            "match_score": 0,
            "summary": "CV nav atpazīts vai satur nepietiekamu informāciju.",
            "strengths": [],
            "missing_requirements": ["Visas JD prasības"],
            "verdict": "not a match"
        }

def generate_report(data):
    strengths = "\n- ".join(data["strengths"]) if data["strengths"] else "(nav)"
    missing = "\n- ".join(data["missing_requirements"]) if data["missing_requirements"] else "(nav)"
    return (
        "# Atbilstības pārskats\n\n"
        f"**Vērtējums:** {data['match_score']}%\n\n"
        f"**Kopsavilkums:** {data['summary']}\n\n"
        "**Stiprās puses:**\n"
        f"- {strengths}\n\n"
        "**Trūkstošās prasības:**\n"
        f"- {missing}\n\n"
        f"**Verdikts:** {data['verdict']}\n"
    )

def process_cv(cv_filename, cv_id):
    jd_text = load_text(os.path.join(INPUT_DIR, "jd.txt"))
    cv_text = load_text(os.path.join(INPUT_DIR, cv_filename))

    prompt = generate_prompt(jd_text, cv_text)

    prompt_path = os.path.join(OUTPUT_DIR, f"cv{cv_id}_prompt.md")
    save_text(prompt_path, prompt)

    response = mock_gemini_response(cv_text)

    json_path = os.path.join(OUTPUT_DIR, f"cv{cv_id}.json")
    save_json(json_path, response)

    report = generate_report(response)
    report_path = os.path.join(OUTPUT_DIR, f"cv{cv_id}_report.md")
    save_text(report_path, report)

    print(f"✓ CV{cv_id} apstrādāts: {json_path}, {report_path}, {prompt_path}")
    return response["match_score"], cv_filename

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    scores = []
    print("\n📊 Kandidātu atbilstības vērtējumi:")
    for i in range(1, 4):
        score, filename = process_cv(f"cv{i}.txt", i)
        scores.append((score, filename))
        print(f"- {filename}: {score}%")

    best = max(scores, key=lambda x: x[0])
    print(f"\n🏆 Vislabāk atbilst darba aprakstam: {best[1]} (Vērtējums: {best[0]}%)")

