# Gemini CV vērtēšanas pieprasījums

## Darba apraksts
{JD teksts no jd.txt}

## Kandidāta CV
{CV teksts no cvN.txt}

## Instrukcija Gemini modelim
Lūdzu, novērtē, cik labi šis CV atbilst darba aprakstam. Atgriez rezultātu šādā JSON formātā:

{
  "match_score": 0-100,
  "summary": "...",
  "strengths": [...],
  "missing_requirements": [...],
  "verdict": "strong match | possible match | not a match"
}
