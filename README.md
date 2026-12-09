# Math AI — Gjimnazi 10–12

Aplikacion web në shqip për ushtrime matematike. Nxënësi zgjedh klasën/temën,
shkruan ushtrimin dhe hapat e zgjidhjes; AI kontrollon hapat dhe jep shpjegim.

## Nisja në kompjuter

Kërkohet Python 3.10 ose më i ri.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Vendos çelësin e API-së në terminal (mos e vendos në kod dhe mos e shpërnda):

Windows PowerShell:
```powershell
$env:OPENAI_API_KEY="çelësi-yt"
python app.py
```

macOS/Linux:
```bash
export OPENAI_API_KEY="çelësi-yt"
python app.py
```

Hap `http://127.0.0.1:5000`.

## Publikimi online që ta përdorin të gjithë

1. Krijo një llogari te një host që mbështet aplikacione Python/Flask (p.sh. Render).
2. Ngarko përmbajtjen e këtij projekti në një repository privat ose publik në GitHub.
3. Krijo një Web Service nga repository.
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Në Environment Variables shto `OPENAI_API_KEY` me çelësin tënd. Opsionale: `OPENAI_MODEL` = `gpt-4o-mini`.
7. Pasi hostimi të përfundojë, shpërnda adresën publike të faqes.

## E rëndësishme

- Projekti është gati si bazë aplikacioni, por nuk publikohet vetë në internet.
- Për kontrollin me AI kërkohet çelës API dhe llogari/faturim te ofruesi i modelit.
- Mos e vendos çelësin API në HTML/JavaScript dhe mos e shpërnda në ZIP.
- Nëse shumë nxënës e përdorin, vendos kufij përdorimi dhe monitoro shpenzimet.
- Ky version nuk ruan emrat, llogaritë ose rezultatet e nxënësve.
- Për përdorim shkollor, kontrollo përgjigjet e AI-së; mund të ketë gabime.
