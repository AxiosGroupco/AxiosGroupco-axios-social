# Genera el HTML de cada pieza de Instagram (diciembre 2026).
# Uso: python3 piezas.py  -> escribe src/html/*.html ; luego node render.js
import os, html

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "html")
os.makedirs(OUT, exist_ok=True)

CSS = """
@font-face{font-family:P;src:url(../poppins-400.woff2);font-weight:400}
@font-face{font-family:P;src:url(../poppins-600.woff2);font-weight:600}
@font-face{font-family:P;src:url(../poppins-700.woff2);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px}
body{font-family:P,sans-serif;color:#fff;overflow:hidden;position:relative;
 background:linear-gradient(160deg,#071726 0%,#0d2c46 55%,#0c3a52 100%)}
body.light{background:#f1f5f9;color:#0b1f33}
.deco{position:absolute;right:-120px;bottom:-160px;width:620px;height:620px;opacity:.28}
.logo{position:absolute;left:80px;top:70px;background:#fff;border-radius:26px;padding:22px 30px}
.logo img{height:88px;display:block}
.wrap{position:absolute;left:80px;right:80px;top:300px;bottom:190px;display:flex;flex-direction:column;justify-content:center}
.kicker{display:flex;align-items:center;gap:20px;font-weight:700;font-size:26px;letter-spacing:7px;color:#4fc3cf;text-transform:uppercase;margin-bottom:34px}
.kicker:before{content:"";width:64px;height:5px;border-radius:3px;background:linear-gradient(90deg,#c8102e,#4fc3cf)}
body.light .kicker{color:#0f6f78}
h1{font-weight:700;font-size:92px;line-height:1.04;letter-spacing:-2px}
h1.m{font-size:76px}
h1.s{font-size:62px;letter-spacing:-1px}
h1 em{font-style:normal;color:#4fc3cf}
body.light h1 em{color:#13808a}
.sub{margin-top:34px;font-size:38px;line-height:1.35;color:#e2e8f0}
body.light .sub{color:#334155}
.foot{position:absolute;left:80px;bottom:70px;font-size:32px;color:#a9b8c9}
body.light .foot{color:#64748b}
.btn{position:absolute;right:80px;bottom:58px;background:#13808a;color:#fff;font-weight:700;font-size:32px;padding:20px 42px;border-radius:50px}
.rows{display:flex;flex-direction:column;gap:18px;margin-top:10px}
.row{display:flex;align-items:center;gap:28px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:24px 30px}
body.light .row{background:#fff;border:1px solid #e2e8f0;box-shadow:0 8px 24px rgba(11,31,51,.06)}
.row .n{flex:0 0 auto;min-width:92px;height:92px;padding:0 14px;border-radius:20px;background:#13808a;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:36px;color:#fff}
.row .n.red{background:#c8102e}
.row .t{font-size:33px;line-height:1.3}
.row .t b{font-weight:700}
.row .t small{display:block;font-size:26px;color:#a9b8c9;margin-top:4px}
body.light .row .t small{color:#64748b}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.cell{display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:22px 30px;font-size:34px}
.cell b{color:#4fc3cf;font-size:40px}
.note{margin-top:30px;font-size:27px;line-height:1.4;color:#a9b8c9}
body.light .note{color:#64748b}
.cta-k{display:inline-block;margin-top:40px;background:#c8102e;color:#fff;font-weight:700;font-size:54px;padding:18px 46px;border-radius:20px;letter-spacing:3px}
.contact{margin-top:44px;font-size:34px;line-height:1.6;color:#e2e8f0}
.contact b{color:#fff}
.page{position:absolute;right:80px;top:110px;font-size:28px;color:#a9b8c9;font-weight:600}
"""

DECO = """<svg class="deco" viewBox="0 0 100 100"><path d="M5 95 L60 40 L50 30 L90 10 L70 50 L62 42 L15 95 Z" fill="#c8102e"/><path d="M30 100 L75 55 L68 48 L98 34 L84 64 L78 58 L40 100 Z" fill="#4fc3cf"/></svg>"""


def page(body_cls, inner, foot=True, btn=None, num=None):
    b = f'<div class="btn">{btn} →</div>' if btn else ""
    n = f'<div class="page">{num}</div>' if num else ""
    f = '<div class="foot">@axiosgroupsas</div>' if foot else ""
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body class="{body_cls}">{DECO if body_cls != 'light' else ''}<div class="logo"><img src="../logo-axios.png"></div>{n}
<div class="wrap">{inner}</div>{f}{b}</body></html>"""


def cover(kicker, title, sub="", size="", btn="Desliza", light=False):
    inner = f'<div class="kicker">{kicker}</div><h1 class="{size}">{title}</h1>'
    if sub:
        inner += f'<div class="sub">{sub}</div>'
    return page("light" if light else "", inner, btn=btn)


def rows(kicker, title, items, note="", size="s", num=None, light=False):
    r = "".join(
        f'<div class="row"><div class="n {"red" if red else ""}">{n}</div><div class="t">{t}</div></div>'
        for n, t, red in items)
    inner = f'<div class="kicker">{kicker}</div><h1 class="{size}" style="margin-bottom:34px">{title}</h1><div class="rows">{r}</div>'
    if note:
        inner += f'<div class="note">{note}</div>'
    return page("light" if light else "", inner, num=num)


def grid(kicker, title, cells, note="", num=None):
    c = "".join(f'<div class="cell"><span>{a}</span><b>{b}</b></div>' for a, b in cells)
    inner = f'<div class="kicker">{kicker}</div><h1 class="s" style="margin-bottom:34px">{title}</h1><div class="grid">{c}</div>'
    if note:
        inner += f'<div class="note">{note}</div>'
    return page("", inner, num=num)


def cta(keyword, title="¿Hablamos?", sub=""):
    inner = f'<div class="kicker">Escríbanos por WhatsApp</div><h1 class="m">{title}</h1>'
    if sub:
        inner += f'<div class="sub">{sub}</div>'
    inner += f'<div><span class="cta-k">{keyword}</span></div>'
    inner += ('<div class="contact">📲 <b>317 452 9094</b> · 301 461 3595 · 310 748 5689<br>'
              '📩 administracion@axiosgroupco.com</div>')
    return page("", inner)


P = {}

# 03 · UVT 2027 (vie 4 dic)
P["p03_uvt"] = [
    cover("Impuestos 2027", "UVT 2027:<br><em>$55.673</em>", "La DIAN propone subirla 6,3 %. Así cambian las cifras que su empresa usa cada mes.", "m"),
    rows("Con la UVT propuesta", "Lo que cambia el 1 de enero", [
        ("10", "<b>Sanción mínima</b><small>$523.740 en 2026 → $556.730 en 2027</small>", True),
        ("27", "<b>Base de retención por compras</b><small>$1.414.098 → $1.503.171</small>", False),
        ("4", "<b>Base de retención por servicios</b><small>$209.496 → $222.692</small>", False),
    ], "Valores en UVT. Es un proyecto de resolución: la cifra final la fija la DIAN antes del 1 de enero. 2026: UVT $52.374.", num="2/3"),
    cta("UVT", "Actualizamos sus tablas para 2027", "Retenciones, nómina y topes listos desde el 1 de enero."),
]

# 04 · Semana con festivo y arranque de retención (lun 7 dic)
P["p04_semana"] = [
    cover("Calendario DIAN", "Semana corta,<br><em>plazos que no esperan</em>",
          "Martes 8 de diciembre es festivo. El jueves 10 arranca la retención en la fuente de noviembre.", "m", btn=None),
]

# 05 · Sin factura no hay deducción (mié 9 dic)
P["p05_soportes"] = [
    cover("Cierre 2026", "Sin factura,<br><em>no hay deducción</em>", "Lo que compre en diciembre sin soporte puede costarle en la renta de 2027.", "m"),
    rows("Antes del 31 de diciembre", "Revise sus soportes", [
        ("1", "<b>Exija factura electrónica</b> por cada compra y gasto del negocio<small>Es requisito para deducir costos y gastos (art. 771-2 ET)</small>", False),
        ("2", "<b>Acepte o reclame</b> las facturas recibidas<small>Los eventos RADIAN dejan trazabilidad</small>", False),
        ("3", "<b>Documento soporte</b> para compras a no obligados a facturar<small>Sin él, el gasto no se soporta</small>", False),
        ("4", "<b>Pague por medios electrónicos</b> cuando pueda<small>Facilita la trazabilidad ante la DIAN</small>", False),
    ], num="2/3"),
    cta("SOPORTES", "¿Sus gastos están bien soportados?", "Revisamos su contabilidad antes del cierre."),
]

# 06 · Asamblea y estados financieros (jue 10 dic)
P["p06_asamblea"] = [
    cover("Cierre 2026", "Su asamblea de 2027<br><em>empieza hoy</em>", "Estados financieros a 31 de diciembre de 2026: lo que su empresa debe tener listo.", "m"),
    rows("Hasta el 31 de marzo de 2027", "Lo que debe presentar", [
        ("1", "<b>Estados financieros</b> bajo NIIF con sus notas", False),
        ("2", "<b>Certificación</b> del representante legal y el contador", False),
        ("3", "<b>Dictamen del revisor fiscal</b>, si su empresa está obligada", False),
        ("4", "<b>Asamblea ordinaria</b>: por regla general, dentro de los 3 primeros meses (art. 422 C. de Co.)", True),
    ], "Revise también lo que digan sus estatutos.", num="2/3"),
    cta("CIERRE", "Cerremos 2026 a tiempo", "Contabilidad al día, estados financieros listos para su asamblea."),
]

# 07 · Hoy vence ICA Bogotá (vie 11 dic)
P["p07_ica"] = [
    cover("Bogotá · Hoy vence", "ICA bimestral<br><em>septiembre - octubre</em>",
          "Régimen común bimestral en Bogotá: plazo hasta hoy, viernes 11 de diciembre de 2026.", "m", btn=None),
]

# 08 · Cómo calcular la prima (lun 14 dic)
P["p08_prima"] = [
    cover("Nómina", "¿Cuánto debe<br>pagar de <em>prima</em>?", "La fórmula, un ejemplo y la fecha límite de diciembre.", "m"),
    rows("Prima de servicios", "La fórmula", [
        ("=", "<b>Salario × días trabajados ÷ 360</b><small>Días del segundo semestre (julio a diciembre)</small>", False),
        ("+", "<b>Incluya el auxilio de transporte</b><small>Para quienes lo reciben (hasta 2 SMMLV)</small>", False),
        ("≈", "<b>Salario variable:</b> use el promedio del semestre", False),
        ("18", "<b>Páguela a más tardar el viernes 18 de diciembre</b><small>El 20 cae domingo (art. 306 CST)</small>", True),
    ], num="2/3"),
    cta("NÓMINA", "Liquidamos su nómina", "Prima, prestaciones, PILA y nómina electrónica."),
]

# 09 · Cómo trabajamos (mié 16 dic)
P["p09_metodo"] = [
    cover("Cómo trabajamos", "Pasar a Axios<br><em>es así de simple</em>", "Tres pasos para que su empresa cumpla a tiempo en 2027.", "m"),
    rows("Paso a paso", "Sin vueltas", [
        ("01", "<b>Diagnóstico</b><small>Revisamos su RUT, sus responsabilidades y su contabilidad actual</small>", False),
        ("02", "<b>Plan de cumplimiento</b><small>Su calendario de obligaciones según NIT, régimen y municipio</small>", False),
        ("03", "<b>Ejecución automatizada</b><small>Procesamos en nuestra plataforma y usted consulta cuando quiera</small>", False),
    ], num="2/3"),
    cta("DIAGNÓSTICO", "Empecemos por el diagnóstico"),
]

# 10 · Lo que sí es seguro para 2027 (jue 17 dic)
P["p10_seguro"] = [
    cover("Impuestos 2027", "Con o sin reforma,<br><em>esto ya es seguro</em>", "Cuatro fechas de 2027 que su empresa debe tener en la agenda.", "m"),
    rows("Agenda 2027", "Anótelas", [
        ("13", "<b>13 al 26 de enero</b>: IVA nov-dic y retención de diciembre<small>Según el último dígito de su NIT</small>", False),
        ("31", "<b>31 de enero</b>: intereses a las cesantías", False),
        ("FEB", "<b>Último día hábil de febrero</b>: inscripción al Régimen SIMPLE", False),
        ("MAR", "<b>31 de marzo</b>: renovación de la matrícula mercantil", True),
    ], "Los cambios de la Ley de Rescate Económico dependen de lo que apruebe el Congreso.", num="2/3"),
    cta("2027", "Planeemos su 2027"),
]

# 11 · Prima hoy (vie 18 dic)
P["p11_prima_hoy"] = [
    cover("Nómina · Recordatorio", "Hoy es el último<br>día hábil para<br>pagar la <em>prima</em>",
          "El plazo legal es el 20 de diciembre, que cae domingo. También vence la dotación.", "s", btn=None),
]

# 12 · Últimos días retención (lun 21 dic)
P["p12_ultimos"] = [
    cover("Calendario DIAN", "Retención de noviembre:<br><em>últimos 3 días</em>",
          "NIT terminado en 8 → hoy, lunes 21<br>NIT terminado en 9 → martes 22<br>NIT terminado en 0 → miércoles 23", "s", btn=None),
]

# 13 · Renovación matrícula (mar 22 dic)
P["p13_matricula"] = [
    cover("Cámara de Comercio", "Renovación de<br>matrícula: <em>hasta el<br>31 de marzo</em>", "Prepare desde ya los datos que le pedirán en 2027.", "s"),
    rows("Tenga a mano", "Para renovar", [
        ("1", "<b>Activos totales a 31 de diciembre de 2026</b><small>Salen de sus estados financieros</small>", False),
        ("2", "<b>Ingresos de la actividad ordinaria</b><small>Definen el tamaño de su empresa</small>", False),
        ("3", "<b>Datos actualizados</b>: dirección, correo y actividad económica", False),
        ("!", "<b>Renovar tarde tiene consecuencias</b><small>La Cámara puede imponer sanciones (art. 33 C. de Co.)</small>", True),
    ], num="2/3"),
    cta("EMPRESA", "Nos encargamos del trámite", "Renovación, reformas y legalización de empresas."),
]

# 14 · Felices fiestas (mié 23 dic)
P["p14_fiestas"] = [
    cover("Axios Group S.A.S.", "Felices fiestas<br><em>y próspero 2027</em>",
          "Gracias por confiar en nuestro equipo. En 2027 seguimos a su lado, con cada cifra en orden.", "m", btn=None),
]

# 15 · Lo que vence en enero (lun 28 dic)
P["p15_enero"] = [
    cover("Calendario DIAN", "Lo que vence en<br><em>enero de 2027</em>", "IVA bimestral nov-dic y retención en la fuente de diciembre.", "m"),
    grid("Último dígito del NIT", "Del 13 al 26 de enero", [
        ("NIT 1", "13"), ("NIT 2", "14"), ("NIT 3", "15"), ("NIT 4", "18"), ("NIT 5", "19"),
        ("NIT 6", "20"), ("NIT 7", "21"), ("NIT 8", "22"), ("NIT 9", "25"), ("NIT 0", "26"),
    ], "Sin dígito de verificación. Además: intereses a las cesantías a más tardar el 31 de enero. ICA Bogotá nov-dic: 12 de febrero.", num="2/3"),
    cta("CALENDARIO", "Le enviamos sus fechas", "Su calendario 2027 según su NIT."),
]

# 16 · Salario mínimo 2027 (mar 29 dic)
P["p16_smmlv"] = [
    cover("Nómina 2027", "Nuevo salario mínimo:<br><em>qué ajustar el 1 de enero</em>", "Lo que cambia en su nómina cuando se fija el SMMLV 2027.", "s"),
    rows("Revise en enero", "Su checklist", [
        ("1", "<b>Salarios</b> de quienes ganan el mínimo", False),
        ("2", "<b>Auxilio de transporte</b> para quienes ganan hasta 2 SMMLV", False),
        ("3", "<b>Aportes a la PILA</b> y bases mínimas de cotización", False),
        ("4", "<b>Retención en la fuente</b> con la UVT 2027", False),
        ("5", "<b>Nómina electrónica</b> de enero con los valores nuevos", True),
    ], num="2/3"),
    cta("NÓMINA", "Su nómina 2027, al día"),
]

# 17 · Propósito 2027 (mié 30 dic)
P["p17_proposito"] = [
    cover("Propósito 2027", "Este año, su<br>contabilidad<br><em>al día</em>", "Un solo equipo para contabilidad, impuestos, nómina y revisoría fiscal.", "m"),
    rows("Por qué Axios", "Lo que gana", [
        ("✓", "<b>Su calendario según su NIT</b>, con alertas antes de cada fecha", False),
        ("✓", "<b>Cálculos trazables a la norma</b>, sin cajas negras", False),
        ("✓", "<b>Plataforma propia</b> para consultar sus estados financieros y vencimientos", False),
        ("✓", "<b>Un equipo que responde</b> cuando lo necesita", False),
    ], num="2/3"),
    cta("2027", "Empiece enero con nosotros"),
]

for name, slides in P.items():
    for i, h in enumerate(slides, 1):
        with open(os.path.join(OUT, f"{name}_s{i}.html"), "w") as fh:
            fh.write(h)
print(sum(len(s) for s in P.values()), "slides")
