"""ARA 1334 Literature Atelier — deterministic local project planner.

Turns a literary inspiration (work / author / theme), a form, a tone,
constraints and a number of days into a writing project plan: title ideas,
a structure with narrative functions, daily prompts, word goals and a
revision checklist. Rule-based and offline: it plans the project, it does
not write the work.
"""
import hashlib
import math
import re
from datetime import date, timedelta
from xml.sax.saxutils import escape

FORMS = {
    "short_story": {"units": 5, "total_words": 6000, "unit": "scene",
                    "arc": ["hook", "inciting", "escalation", "crisis", "resolution"]},
    "novella": {"units": 8, "total_words": 30000, "unit": "chapter",
                "arc": ["hook", "inciting", "escalation", "midpoint",
                        "complication", "crisis", "climax", "coda"]},
    "play": {"units": 6, "total_words": 12000, "unit": "scene",
             "arc": ["hook", "inciting", "escalation", "midpoint", "climax", "resolution"]},
    "essay": {"units": 5, "total_words": 5000, "unit": "section",
              "arc": ["thesis", "context", "argument", "counterpoint", "synthesis"]},
    "collection": {"units": 6, "total_words": 18000, "unit": "piece",
                   "arc": ["opening_piece", "variation", "deepening",
                           "contrast", "echo", "closing_piece"]},
}
ALIASES = {"conto": "short_story", "cuento": "short_story", "romance_curto": "novella",
           "novela_corta": "novella", "peca": "play", "peça": "play", "obra": "play",
           "ensaio": "essay", "ensayo": "essay", "coletanea": "collection",
           "coletânea": "collection", "coleccion": "collection", "colección": "collection"}
TONES = ["lyrical", "ironic", "dark", "hopeful", "playful", "melancholic"]
LANGS = ("en", "pt", "es")
DEMO_DATE = "2026-12-17"

L = {
 "en": {
  "forms": {"short_story": "short story", "novella": "novella", "play": "play",
            "essay": "essay", "collection": "collection"},
  "tones": {"lyrical": "lyrical", "ironic": "ironic", "dark": "dark",
            "hopeful": "hopeful", "playful": "playful", "melancholic": "melancholic"},
  "units": {"scene": "Scene", "chapter": "Chapter", "section": "Section", "piece": "Piece"},
  "functions": {
    "hook": "Opening hook — a concrete image that poses the central question",
    "inciting": "Inciting incident — the event that breaks the ordinary world",
    "escalation": "Escalation — each choice raises the cost of the theme",
    "midpoint": "Midpoint turn — new information reverses what seemed true",
    "complication": "Complication — the constraint bites and options narrow",
    "crisis": "Crisis — the hardest choice, with no clean way out",
    "climax": "Climax — the choice is made and paid for",
    "resolution": "Resolution — the new ordinary, changed by the theme",
    "coda": "Coda — a final image that echoes the opening, transformed",
    "thesis": "Thesis — the claim, stated plainly and at risk",
    "context": "Context — where the question comes from and why now",
    "argument": "Argument — evidence and examples in rising order",
    "counterpoint": "Counterpoint — the strongest objection, taken seriously",
    "synthesis": "Synthesis — what the reader should carry away",
    "opening_piece": "Opening piece — sets the motif and the rules of the set",
    "variation": "Variation — same motif, another voice or century",
    "deepening": "Deepening — the motif at its most intimate",
    "contrast": "Contrast — the motif inverted or played for tension",
    "echo": "Echo — an earlier image returns with new weight",
    "closing_piece": "Closing piece — resolves the motif without closing the question"},
  "titles": ["The {Theme} Papers", "Notes on {theme}", "A {tone} Cartography of {theme}",
             "What the {theme} Kept", "Letters Never Sent About {theme}",
             "The Last {Theme} of the Season", "An Inventory of {theme}",
             "Where {theme} Begins Again"],
  "phases": {"explore": "Explore", "draft": "Draft", "deepen": "Deepen",
             "revise": "Revise", "polish": "Polish"},
  "prompts": {
    "explore": "Read/reread a passage of your inspiration and list 10 concrete details you can transform — not copy — around “{theme}”. Note how constraint “{constraint}” could shape them.",
    "draft": "Draft {unit} {n} ({function}) in one sitting. Stay with “{theme}”, keep the {tone} tone, and end the session mid-scene so tomorrow starts moving.",
    "deepen": "Return to {unit} {n}: cut the weakest paragraph, then add one sensory detail and one line of subtext that serves “{theme}” without explaining it.",
    "revise": "Revise {unit} {n} against the checklist: check the narrative function, the {tone} tone and constraint “{constraint}”. Mark every sentence that only repeats.",
    "polish": "Polish {unit} {n} aloud: rhythm, repeated words, opening and closing lines. Confirm the piece still answers the question raised by “{theme}”."},
  "checklist": [
    "Does each unit fulfil its narrative function, or only fill pages?",
    "Is the inspiration transformed (new voice, setting, stakes) rather than imitated?",
    "Are quotations minimal, attributed, and within copyright limits?",
    "Does the tone stay deliberate from the first to the last page?",
    "Are all chosen constraints honoured — or consciously broken once, for effect?",
    "Does every scene/section change something (knowledge, power, feeling)?",
    "Read the opening and closing side by side: does the echo land?",
    "Cut 5% of the words without losing a single necessary image."],
  "inspired_by": "Inspired by",
 },
 "pt": {
  "forms": {"short_story": "conto", "novella": "romance curto", "play": "peça",
            "essay": "ensaio", "collection": "coletânea"},
  "tones": {"lyrical": "lírico", "ironic": "irônico", "dark": "sombrio",
            "hopeful": "esperançoso", "playful": "lúdico", "melancholic": "melancólico"},
  "units": {"scene": "Cena", "chapter": "Capítulo", "section": "Seção", "piece": "Peça"},
  "functions": {
    "hook": "Gancho de abertura — uma imagem concreta que levanta a pergunta central",
    "inciting": "Incidente incitante — o evento que rompe o mundo comum",
    "escalation": "Escalada — cada escolha aumenta o custo do tema",
    "midpoint": "Virada do meio — uma informação nova inverte o que parecia verdade",
    "complication": "Complicação — a restrição aperta e as opções diminuem",
    "crisis": "Crise — a escolha mais difícil, sem saída limpa",
    "climax": "Clímax — a escolha é feita e paga",
    "resolution": "Resolução — o novo comum, mudado pelo tema",
    "coda": "Coda — uma imagem final que ecoa a abertura, transformada",
    "thesis": "Tese — a afirmação, dita com clareza e em risco",
    "context": "Contexto — de onde vem a pergunta e por que agora",
    "argument": "Argumento — evidências e exemplos em ordem crescente",
    "counterpoint": "Contraponto — a objeção mais forte, levada a sério",
    "synthesis": "Síntese — o que o leitor deve levar consigo",
    "opening_piece": "Peça de abertura — define o motivo e as regras do conjunto",
    "variation": "Variação — mesmo motivo, outra voz ou outro século",
    "deepening": "Aprofundamento — o motivo no seu ponto mais íntimo",
    "contrast": "Contraste — o motivo invertido ou jogado em tensão",
    "echo": "Eco — uma imagem anterior volta com peso novo",
    "closing_piece": "Peça de fecho — resolve o motivo sem fechar a pergunta"},
  "titles": ["Os Papéis de {theme}", "Notas sobre {theme}", "Uma Cartografia {tone} de {theme}",
             "O Que {theme} Guardou", "Cartas Nunca Enviadas sobre {theme}",
             "O Último {Theme} da Estação", "Um Inventário de {theme}",
             "Onde {theme} Recomeça"],
  "phases": {"explore": "Explorar", "draft": "Rascunhar", "deepen": "Aprofundar",
             "revise": "Revisar", "polish": "Polir"},
  "prompts": {
    "explore": "Leia/releia um trecho da sua inspiração e liste 10 detalhes concretos que você pode transformar — não copiar — em torno de “{theme}”. Anote como a restrição “{constraint}” pode moldá-los.",
    "draft": "Rascunhe {unit} {n} ({function}) numa sentada só. Fique com “{theme}”, mantenha o tom {tone} e termine a sessão no meio da cena para amanhã começar em movimento.",
    "deepen": "Volte a {unit} {n}: corte o parágrafo mais fraco e acrescente um detalhe sensorial e uma linha de subtexto que sirva a “{theme}” sem explicá-lo.",
    "revise": "Revise {unit} {n} com a checklist: confira a função narrativa, o tom {tone} e a restrição “{constraint}”. Marque toda frase que só repete.",
    "polish": "Faça o polimento de {unit} {n} em voz alta: ritmo, palavras repetidas, primeira e última linhas. Confirme que a peça ainda responde à pergunta levantada por “{theme}”."},
  "checklist": [
    "Cada unidade cumpre sua função narrativa ou só enche páginas?",
    "A inspiração foi transformada (nova voz, cenário, apostas) em vez de imitada?",
    "As citações são mínimas, atribuídas e dentro dos limites de direitos autorais?",
    "O tom se mantém deliberado da primeira à última página?",
    "Todas as restrições escolhidas foram cumpridas — ou quebradas uma vez, de propósito?",
    "Cada cena/seção muda alguma coisa (conhecimento, poder, sentimento)?",
    "Leia abertura e fecho lado a lado: o eco funciona?",
    "Corte 5% das palavras sem perder nenhuma imagem necessária."],
  "inspired_by": "Inspirado em",
 },
 "es": {
  "forms": {"short_story": "cuento", "novella": "novela corta", "play": "obra de teatro",
            "essay": "ensayo", "collection": "colección"},
  "tones": {"lyrical": "lírico", "ironic": "irónico", "dark": "oscuro",
            "hopeful": "esperanzador", "playful": "lúdico", "melancholic": "melancólico"},
  "units": {"scene": "Escena", "chapter": "Capítulo", "section": "Sección", "piece": "Pieza"},
  "functions": {
    "hook": "Gancho inicial — una imagen concreta que plantea la pregunta central",
    "inciting": "Incidente incitante — el suceso que rompe el mundo ordinario",
    "escalation": "Escalada — cada elección sube el coste del tema",
    "midpoint": "Giro de mitad — una información nueva invierte lo que parecía verdad",
    "complication": "Complicación — la restricción aprieta y las opciones se estrechan",
    "crisis": "Crisis — la elección más difícil, sin salida limpia",
    "climax": "Clímax — la elección se hace y se paga",
    "resolution": "Resolución — lo ordinario nuevo, cambiado por el tema",
    "coda": "Coda — una imagen final que hace eco de la apertura, transformada",
    "thesis": "Tesis — la afirmación, dicha con claridad y en riesgo",
    "context": "Contexto — de dónde viene la pregunta y por qué ahora",
    "argument": "Argumento — pruebas y ejemplos en orden creciente",
    "counterpoint": "Contrapunto — la objeción más fuerte, tomada en serio",
    "synthesis": "Síntesis — lo que el lector debe llevarse",
    "opening_piece": "Pieza de apertura — define el motivo y las reglas del conjunto",
    "variation": "Variación — mismo motivo, otra voz u otro siglo",
    "deepening": "Profundización — el motivo en su punto más íntimo",
    "contrast": "Contraste — el motivo invertido o jugado en tensión",
    "echo": "Eco — una imagen anterior vuelve con peso nuevo",
    "closing_piece": "Pieza de cierre — resuelve el motivo sin cerrar la pregunta"},
  "titles": ["Los Papeles de {theme}", "Notas sobre {theme}", "Una Cartografía {tone} de {theme}",
             "Lo Que {theme} Guardó", "Cartas Nunca Enviadas sobre {theme}",
             "El Último {Theme} de la Temporada", "Un Inventario de {theme}",
             "Donde {theme} Vuelve a Empezar"],
  "phases": {"explore": "Explorar", "draft": "Borrador", "deepen": "Profundizar",
             "revise": "Revisar", "polish": "Pulir"},
  "prompts": {
    "explore": "Lee/relee un pasaje de tu inspiración y lista 10 detalles concretos que puedas transformar — no copiar — en torno a «{theme}». Anota cómo la restricción «{constraint}» puede moldearlos.",
    "draft": "Escribe el borrador de {unit} {n} ({function}) de una sentada. Quédate con «{theme}», mantén el tono {tone} y termina la sesión a mitad de escena para que mañana empiece en movimiento.",
    "deepen": "Vuelve a {unit} {n}: corta el párrafo más débil y añade un detalle sensorial y una línea de subtexto que sirva a «{theme}» sin explicarlo.",
    "revise": "Revisa {unit} {n} con la lista: comprueba la función narrativa, el tono {tone} y la restricción «{constraint}». Marca cada frase que solo repite.",
    "polish": "Pule {unit} {n} en voz alta: ritmo, palabras repetidas, primera y última líneas. Confirma que la pieza aún responde a la pregunta de «{theme}»."},
  "checklist": [
    "¿Cada unidad cumple su función narrativa o solo llena páginas?",
    "¿La inspiración está transformada (nueva voz, escenario, apuestas) en vez de imitada?",
    "¿Las citas son mínimas, atribuidas y dentro de los límites de derechos de autor?",
    "¿El tono se mantiene deliberado de la primera a la última página?",
    "¿Se cumplen todas las restricciones — o se rompe una, a propósito, por efecto?",
    "¿Cada escena/sección cambia algo (conocimiento, poder, sentimiento)?",
    "Lee apertura y cierre lado a lado: ¿funciona el eco?",
    "Corta el 5% de las palabras sin perder ninguna imagen necesaria."],
  "inspired_by": "Inspirado en",
 },
}

def demo_input():
    return {
        "inspiration": {"work": "Dom Casmurro", "author": "Machado de Assis",
                        "theme": "jealousy and unreliable memory in a coastal town"},
        "form": "novella", "tone": "melancholic",
        "constraints": ["first-person narrator", "letters as documents",
                        "no chapter over 4,500 words"],
        "days": 14, "session_minutes": 45, "start_date": DEMO_DATE,
    }

def _text(value, field, maxlen=160):
    if value is None:
        return ""
    if not isinstance(value, str):
        raise ValueError(f"{field} must be a string")
    value = " ".join(value.split())
    if len(value) > maxlen:
        raise ValueError(f"{field} must be at most {maxlen} characters")
    return value

def _int(value, field, lo, hi, default):
    if value is None:
        return default
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field} must be an integer between {lo} and {hi}")
    if not lo <= value <= hi:
        raise ValueError(f"{field} must be between {lo} and {hi} (got {value})")
    return value

def _distribute(total, weights):
    raw = [total * w / sum(weights) for w in weights]
    out = [int(math.floor(r)) for r in raw]
    for i in sorted(range(len(raw)), key=lambda i: raw[i] - out[i], reverse=True):
        if sum(out) >= total:
            break
        out[i] += 1
    out[-1] += total - sum(out)
    return out

def create_project(data, lang="en"):
    if lang not in LANGS:
        raise ValueError(f"lang must be one of {', '.join(LANGS)}")
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    insp = data.get("inspiration") or {}
    if not isinstance(insp, dict):
        raise ValueError("inspiration must be an object with work/author/theme")
    work = _text(insp.get("work", data.get("work")), "inspiration.work", 120)
    author = _text(insp.get("author", data.get("author")), "inspiration.author", 80)
    theme = _text(insp.get("theme", data.get("theme")), "inspiration.theme", 160)
    if not theme and not work:
        raise ValueError("inspiration.theme (or inspiration.work) is required — "
                         "say what the project is inspired by")
    if not theme:
        theme = work
    form_raw = _text(data.get("form"), "form", 40).lower().replace(" ", "_").replace("-", "_")
    form = ALIASES.get(form_raw, form_raw)
    if form not in FORMS:
        raise ValueError("form must be one of: " + ", ".join(FORMS) +
                         f" (got {data.get('form')!r})")
    tone = _text(data.get("tone"), "tone", 40).lower() or "lyrical"
    if tone not in TONES:
        raise ValueError("tone must be one of: " + ", ".join(TONES) +
                         f" (got {data.get('tone')!r})")
    raw_cons = data.get("constraints") or []
    if isinstance(raw_cons, str):
        raw_cons = [c for c in re.split(r"[;\n]", raw_cons) if c.strip()]
    if not isinstance(raw_cons, list):
        raise ValueError("constraints must be a list of strings (or one ';'-separated string)")
    constraints = [_text(c, "constraints[]", 80) for c in raw_cons if str(c).strip()]
    if len(constraints) > 6:
        raise ValueError("constraints: at most 6 constraints keep a plan usable")
    days = _int(data.get("days"), "days", 1, 90, 14)
    minutes = _int(data.get("session_minutes"), "session_minutes", 15, 240, 45)
    start_raw = _text(data.get("start_date"), "start_date", 10) or DEMO_DATE
    try:
        start = date.fromisoformat(start_raw)
    except ValueError:
        raise ValueError("start_date must be an ISO date (YYYY-MM-DD)") from None

    spec = FORMS[form]
    t = L[lang]
    total = spec["total_words"]
    seed = int(hashlib.sha256(
        f"{work}|{author}|{theme}|{form}|{tone}|{days}".encode()).hexdigest()[:8], 16)
    words = theme.split()[:5]
    while words and words[-1].lower() in {"in", "of", "and", "the", "a", "em", "de",
                                          "e", "o", "en", "y", "la", "el", "una"}:
        words.pop()
    theme_short = " ".join(words) or theme
    title_pool = [tpl.format(theme=theme_short, Theme=theme_short[:1].upper() + theme_short[1:],
                             tone=t["tones"][tone]) for tpl in t["titles"]]
    titles = [title_pool[(seed + i * 3) % len(title_pool)] for i in range(5)]
    titles = list(dict.fromkeys(titles))
    while len(titles) < 5:  # pragma: no cover - pool has 8, step 3 is coprime
        titles.append(title_pool[len(titles)])

    weights = [0.9, 1.0, 1.1, 1.2, 1.15, 1.25, 1.1, 0.8][:spec["units"]]
    unit_words = _distribute(total, weights)
    unit_name = t["units"][spec["unit"]]
    structure = []
    for i, fn in enumerate(spec["arc"]):
        structure.append({
            "n": i + 1, "unit": unit_name, "function_key": fn,
            "title": f"{unit_name} {i + 1} — {t['functions'][fn].split(' — ')[0]}",
            "function": t["functions"][fn], "target_words": unit_words[i],
        })

    def phase_of(i):
        frac = i / max(days - 1, 1)
        if days <= 3:
            return ["explore", "draft", "polish"][min(i, 2)]
        if frac < 0.15:
            return "explore"
        if frac < 0.65:
            return "draft"
        if frac < 0.8:
            return "deepen"
        if frac < 0.93:
            return "revise"
        return "polish"

    phase_weight = {"explore": 0.5, "draft": 1.0, "deepen": 0.8, "revise": 0.6, "polish": 0.4}
    phases = [phase_of(i) for i in range(days)]
    daily_words = _distribute(total, [phase_weight[p] for p in phases])
    daily = []
    for i in range(days):
        unit = structure[i % len(structure)]
        constraint = constraints[i % len(constraints)] if constraints else "—"
        prompt = t["prompts"][phases[i]].format(
            theme=theme_short, tone=t["tones"][tone], constraint=constraint,
            unit=unit_name.lower(), n=unit["n"],
            function=unit["function"].split(" — ")[0].lower())
        daily.append({
            "day": i + 1, "date": (start + timedelta(days=i)).isoformat(),
            "phase": phases[i], "phase_label": t["phases"][phases[i]],
            "unit": unit["n"], "prompt": prompt,
            "target_words": daily_words[i], "minutes": minutes,
        })

    inspired = " · ".join(x for x in [work, author] if x)
    return {
        "agent": "ara1334", "lang": lang,
        "inspiration": {"work": work, "author": author, "theme": theme,
                        "label": f"{t['inspired_by']}: {inspired}" if inspired else theme},
        "form": form, "form_label": t["forms"][form],
        "tone": tone, "tone_label": t["tones"][tone],
        "constraints": constraints, "days": days, "session_minutes": minutes,
        "start_date": start.isoformat(),
        "end_date": (start + timedelta(days=days - 1)).isoformat(),
        "title_ideas": titles, "structure": structure, "daily_prompts": daily,
        "checklist": list(t["checklist"]),
        "totals": {
            "total_words": total, "units": spec["units"],
            "words_per_day": round(total / days),
            "words_per_session": daily_words[days // 2],
            "pace_words_per_minute": round(total / days / minutes, 1),
            "total_minutes": days * minutes,
        },
    }

def chart_svg(plan=None):
    plan = plan or create_project(demo_input())
    daily = plan["daily_prompts"]
    W, H, base, top = 920, 460, 380, 70
    peak = max(d["target_words"] for d in daily) or 1
    slot = (W - 140) / len(daily)
    bars, cum, points = [], 0, []
    total = plan["totals"]["total_words"]
    for i, d in enumerate(daily):
        x = 80 + i * slot
        h = (base - top) * d["target_words"] / peak
        color = "#fb923c" if d["phase"] == "draft" else "#fa8072"
        bars.append(f'<rect x="{x + 3:.1f}" y="{base - h:.1f}" width="{slot - 6:.1f}" '
                    f'height="{h:.1f}" rx="6" fill="{color}" opacity="0.92"/>')
        bars.append(f'<text x="{x + slot / 2:.1f}" y="{base + 22}" text-anchor="middle" '
                    f'fill="#f3c6bd" font-size="12">{d["day"]}</text>')
        cum += d["target_words"]
        points.append(f"{x + slot / 2:.1f},{base - (base - top) * cum / total:.1f}")
    title = escape(plan["title_ideas"][0])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<rect width="{W}" height="{H}" rx="24" fill="#1d100e"/>
<text x="80" y="42" fill="#fff1ec" font-family="system-ui,sans-serif" font-size="24" font-weight="700">ARA 1334 · {title}</text>
<text x="80" y="66" fill="#f3c6bd" font-family="system-ui,sans-serif" font-size="14">{escape(plan["form_label"])} · {escape(plan["tone_label"])} · {plan["days"]} days · {total} words — daily word goals (bars) and cumulative progress (line)</text>
<line x1="80" y1="{base}" x2="{W - 60}" y2="{base}" stroke="#fa8072" stroke-opacity="0.5"/>
{''.join(bars)}
<polyline points="{' '.join(points)}" fill="none" stroke="#ffd9a0" stroke-width="3.5" stroke-linejoin="round"/>
<text x="80" y="{H - 18}" fill="#f3c6bd" font-family="system-ui,sans-serif" font-size="13">Day → · salmon = explore/deepen/revise/polish · orange = drafting · generated locally by ara1334 grafico</text>
</svg>
'''
