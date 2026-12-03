"""Genera el post de LinkedIn de la semana.

Flujo: calendario.md (primer tema 'pendiente') -> datos Sol Data (API Gijón)
-> agente redactor -> agente corrector -> posts/<fecha>-<slug>.txt -> publicar.html

Uso:
    python generar_post.py            # genera el siguiente post pendiente
    python generar_post.py --html     # solo regenera publicar.html

Requisitos: pip install anthropic requests
Credenciales: `ant auth login` (o ANTHROPIC_API_KEY) y, si la API lo pide, GIJON_API_TOKEN.
"""
import html
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

import requests

BASE = Path(__file__).parent
API = os.environ.get("GIJON_API_URL", "https://gijon-api-935513392622.europe-west1.run.app")
MODEL = "claude-opus-5-5"


# ---------- datos ----------
def api(path):
    headers = {}
    if os.environ.get("GIJON_API_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GIJON_API_TOKEN']}"
    r = requests.get(f"{API}/v1/gijon/{path}", headers=headers, timeout=60)
    r.raise_for_status()
    return r.json()


def datos_sol_data():
    """Resumen compacto: lo justo para que el redactor no invente nada."""
    rows = api("valuation/current")["rows"]
    coef = {c["barrio"]: c for c in api("coefficients/current")["rows"]}
    eur = api("euribor/current")["rows"][0]
    barrios = []
    total = None
    for r in rows:
        item = {
            "barrio": r["barrio_label"],
            "mes": r["month_start"][:7],
            "precio_medio_sol_data_m2": r["professional_price_m2"],
            "precio_anunciado_portal_m2": r["idealista_price_m2"],
            "viviendas_a_la_venta": r["viviendas_a_la_venta"],
            "compradores_potenciales": r["compradores_potenciales"],
            "dias_medios_venta": r["tiempo_medio_venta"],
            "variacion_6_meses_pct": r["variacion_menos_6_meses_pct"],
            "prevision_interanual_pct": r["variacion_interanual_prevista_pct"],
            "prevision_6m_m2": {"medio": r["precio_medio_plus_6m"], "min": r["precio_minimo_plus_6m"], "max": r["precio_maximo_plus_6m"]},
        }
        c = coef.get(r["barrio_label"])
        if c:
            item["valor_extras_eur"] = {k: c[k] for k in ("ascensor", "exterior", "reformado", "garaje", "trastero")}
        if r["barrio_label"].upper() == "TOTAL":
            total = item
        else:
            barrios.append(item)
    return {"gijon_total": total, "barrios": barrios,
            "euribor_12m": {"mes": eur["period_date"][:7], "pct": eur["euribor_12m_pct"]}}


# ---------- calendario ----------
def siguiente_tema():
    for linea in (BASE / "calendario.md").read_text(encoding="utf-8").splitlines():
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) == 7 and celdas[6] == "pendiente":
            _, fecha, linea_ed, tema, angulo, datos, _ = celdas
            return {"fecha": fecha, "linea": linea_ed, "tema": tema, "angulo": angulo, "datos_sugeridos": datos}
    return None


def marcar(fecha, estado):
    p = BASE / "calendario.md"
    txt = p.read_text(encoding="utf-8")
    txt = re.sub(rf"(\| {re.escape(fecha)} \|.*\| )pendiente( \|)", rf"\g<1>{estado}\2", txt)
    p.write_text(txt, encoding="utf-8")


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:50]


# ---------- agentes ----------
def llamar(client, system, user):
    resp = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        thinking={"type": "adaptive"},
        output_config={"effort": "high"},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    if resp.stop_reason == "refusal":
        raise RuntimeError("El modelo rechazó la petición; revisa el tema.")
    return "".join(b.text for b in resp.content if b.type == "text").strip()


def generar(tema, datos, notas=""):
    import anthropic

    client = anthropic.Anthropic()
    estilo = (BASE / "prompts/estilo.md").read_text(encoding="utf-8")
    redactor = (BASE / "prompts/redactor.md").read_text(encoding="utf-8") + "\n\n" + estilo
    corrector = (BASE / "prompts/corrector.md").read_text(encoding="utf-8") + "\n\n" + estilo
    datos_txt = json.dumps(datos, ensure_ascii=False)

    borrador = llamar(client, redactor,
                      f"TEMA: {tema['tema']}\nLÍNEA: {tema['linea']}\nÁNGULO: {tema['angulo']}\n"
                      f"DATOS SUGERIDOS: {tema['datos_sugeridos']}\nNOTAS: {notas}\n\nDATOS SOL DATA:\n{datos_txt}")
    revisado = llamar(client, corrector, f"BORRADOR:\n{borrador}\n\nDATOS SOL DATA:\n{datos_txt}")
    post, _, notas_rev = revisado.partition("===NOTAS===")
    return post.replace("===POST===", "").strip(), notas_rev.strip()


# ---------- página de publicación ----------
def construir_html():
    tarjetas = []
    for f in sorted((BASE / "posts").glob("*.txt"), reverse=True):
        texto = f.read_text(encoding="utf-8").strip()
        notas = f.with_suffix(".notas.md")
        nota_html = f"<details><summary>Notas del corrector</summary><pre>{html.escape(notas.read_text(encoding='utf-8'))}</pre></details>" if notas.exists() else ""
        tarjetas.append(
            f'<article><h2>{html.escape(f.stem)}</h2><small>{len(texto)} caracteres</small>'
            f'<pre class="post">{html.escape(texto)}</pre>{nota_html}'
            f'<button onclick="publicar(this)">Copiar y abrir LinkedIn</button></article>')
    page = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Posts LinkedIn · Gijón</title>
<style>body{{font-family:system-ui,sans-serif;max-width:760px;margin:2rem auto;padding:0 1rem;background:#f4f2ee;color:#1d1d1d}}
article{{background:#fff;border-radius:12px;padding:1.2rem 1.4rem;margin:1.2rem 0;box-shadow:0 1px 3px #0002}}
h2{{font-size:1rem;margin:0}}small{{color:#666}}pre{{white-space:pre-wrap;font:inherit;line-height:1.5}}
button{{background:#0a66c2;color:#fff;border:0;border-radius:20px;padding:.6rem 1.2rem;font-weight:600;cursor:pointer}}</style></head>
<body><h1>Posts listos para LinkedIn</h1>
<p>El botón copia el texto y abre LinkedIn con el post ya escrito en tu perfil. Para la página de empresa: abre la página, "Crear publicación" y pega (Ctrl/Cmd+V).</p>
{''.join(tarjetas)}
<script>async function publicar(b){{const t=b.parentElement.querySelector('.post').innerText;
try{{await navigator.clipboard.writeText(t);b.textContent='Copiado ✓ abriendo LinkedIn…'}}catch(e){{}}
window.open('https://www.linkedin.com/feed/?shareActive=true&text='+encodeURIComponent(t),'_blank');}}</script>
</body></html>"""
    (BASE / "publicar.html").write_text(page, encoding="utf-8")


def main():
    if "--html" not in sys.argv:
        tema = siguiente_tema()
        if not tema:
            sys.exit("No quedan temas 'pendiente' en calendario.md")
        post, notas = generar(tema, datos_sol_data())
        destino = BASE / "posts" / f"{tema['fecha']}-{slug(tema['tema'])}.txt"
        destino.write_text(post + "\n", encoding="utf-8")
        destino.with_suffix(".notas.md").write_text(notas + "\n", encoding="utf-8")
        marcar(tema["fecha"], "borrador")
        print(f"Post creado: {destino.name}\n\n{post}\n\n--- Notas del corrector ---\n{notas}")
    construir_html()
    print(f"\nPágina de publicación: {BASE / 'publicar.html'}")


if __name__ == "__main__":
    main()
