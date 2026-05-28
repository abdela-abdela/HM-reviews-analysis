import os
import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

CSV_INPUT   = "hm_reviews.csv"
FILE_OUTPUT = "hm_rapport.md"
MODEL       = "gpt-4o-mini"

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# 1. Ladda och filtrera data
def load_reviews(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="utf-8-sig")
    print(f"✓ Laddade {len(df)} recensioner totalt")
    return df



# 2. Formatera reviews för prompt 
def format_reviews(df: pd.DataFrame) -> str:
    lines = []
    for _, row in df.iterrows():
        title  = str(row.get("title", "")).strip()
        review = str(row.get("review", "")).strip()
        rating = row.get("rating", "?")
        lines.append(f"[Betyg: {rating}] {title} — {review}")
    return "\n\n".join(lines)


# 3. Analysera med LLM 
SYSTEM_PROMPT = """
Du är en senior analytiker inom konsumentbeteende och detaljhandel.
Skriv en detaljerad och välmotiverad analys på 1000 ord av den övergripande kundupplevelsen.
Svara ENBART med Markdown – ingen inledande text utanför strukturen.
"""

ANALYSIS_PROMPT = """
Nedan följer {n} recensioner av H&M från Trustpilot med varierande betyg (1–5 stjärnor).
Analysera samtliga recensioner noggrant och skriv en rapport med exakt följande struktur:

## 1. Sammanfattning
Skriv en detaljerad och välmotiverad analys av den övergripande kundupplevelsen.
Lyft fram de viktigaste mönstren i datan, diskutera vad som driver missnöje respektive nöjdhet,
och ge en nyanserad bild av H&Ms styrkor och svagheter ur ett konsumentperspektiv.

## 2. Topp 5 – Vad konsumenterna är mest missnöjda med
För varje tema:
- [Temanamn]: Beskriv mer utförligt vad missnöjet handlar om och vad som driver det,
  med konkreta exempel från recensionerna.

## 3. Topp 3 – Vad konsumenterna uppskattar mest
För varje tema:
- [Temanamn]: Beskriv mer utförligt vad kunderna är nöjda med och varför det upplevs positivt,
  med konkreta exempel från recensionerna.

## 4. Strategiska rekommendationer
Ge ett antal konkreta och detaljerade åtgärdsförslag – bygg vidare på styrkorna och åtgärda svagheterna.
För varje rekommendation:
- [Åtgärdsrubrik]: Vad H&M bör göra och varför det stärker kundupplevelsen. Hur H&M kan öka sin försäljning genom att förbättra kundupplevelsen. Ge gärna exempel på hur andra företag har lyckats med liknande åtgärder.

Svara mer detaljerat och enbart med Markdown-text.
---

Recensioner:

{reviews}
"""

def analyze(df: pd.DataFrame) -> str:
    prompt = ANALYSIS_PROMPT.format(
        n       = len(df),
        reviews = format_reviews(df),
    )

    print("  Skickar till LLM för analys…")
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.3,
        max_tokens=3000,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": prompt},
        ],
    )
    return response.choices[0].message.content


# 4. Spara rapport 
def save_report(report: str):
    with open(FILE_OUTPUT, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"✓ Rapport sparad: {FILE_OUTPUT}")


def main():
    print("\n--- H&M Recension Analys ---\n")
 
    df = load_reviews(CSV_INPUT)
    report  = analyze(df)
    save_report(report)
 
    print("\n✓ Klar! Se hm_rapport.md\n")
    print(report)
 
 
if __name__ == "__main__":
    main()