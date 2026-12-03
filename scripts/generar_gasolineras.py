# -*- coding: utf-8 -*-
"""Generador estático de Programmatic SEO para gasolinerahoy (Vertical 2)."""
import html
import json
import os
import re
import unicodedata
from datetime import datetime

BASE_URL = "https://v3digitales.github.io/gasolinerahoy"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("GASOLINERAHOY_OUT") or os.path.join(BASE_DIR, "dist")

COMBUSTIBLES = [
    ("g95", "Gasolina 95 E5", "Precio Gasolina 95 E5"),
    ("gasoleo", "Gasóleo A", "Precio Gasoleo A"),
    ("g98", "Gasolina 98 E5", "Precio Gasolina 98 E5"),
    ("glp", "GLP (Autogás)", "Precio Gases licuados del petróleo"),
]

MUNICIPIOS_PRIORITARIOS = {
    "madrid", "mostoles", "navalcarnero", "alcorcon", "fuenlabrada", "getafe", "leganes",
    "alcala-de-henares", "torrejon-de-ardoz", "parla", "alcobendas", "las-rozas-de-madrid",
    "san-sebastian-de-los-reyes", "pozuelo-de-alarcon", "rivas-vaciamadrid", "valdemoro",
    "barcelona", "hospitalet-de-llobregat-l", "badalona", "terrassa", "sabadell",
    "valencia", "alicante-alacant", "elche-elx", "castellon-de-la-plana-castello-de-la-plana",
    "sevilla", "malaga", "cordoba", "granada", "jerez-de-la-frontera", "marbella",
    "zaragoza", "murcia", "palma", "las-palmas-de-gran-canaria", "bilbao",
    "vitoria-gasteiz", "san-sebastian-donostia", "valladolid", "vigo", "a-coruna",
    "oviedo", "gijon", "pamplona-iruna", "santander", "toledo", "albacete", "burgos", "salamanca",
}

CSS_CARRETERA = """:root {
  --bg: #0F172A;
  --surface: #1E293B;
  --surface-2: #263348;
  --border: #334155;
  --ink: #F8FAFC;
  --muted: #94A3B8;
  --cheap: #10B981;
  --cheap-bg: rgba(16, 185, 129, 0.14);
  --mid: #F59E0B;
  --mid-bg: rgba(245, 158, 11, 0.14);
  --high: #EF4444;
  --high-bg: rgba(239, 68, 68, 0.14);
}
*, *::before, *::after { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  line-height: 1.5;
  overflow-x: hidden;
}
h1, h2, h3 {
  font-family: 'Space Grotesk', 'Inter', sans-serif;
  letter-spacing: -0.02em;
  line-height: 1.18;
}
.mono {
  font-family: 'JetBrains Mono', ui-monospace, monospace;
  font-variant-numeric: tabular-nums;
}
a { color: #38BDF8; text-decoration: none; }
a:hover { text-decoration: underline; }
.wrap { max-width: 1140px; margin: 0 auto; padding: 0 18px; }

.topbar {
  background: rgba(15, 23, 42, 0.95);
  border-bottom: 1px solid var(--border);
  position: sticky;
  top: 0;
  z-index: 40;
  backdrop-filter: blur(8px);
}
.topbar-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 60px;
  gap: 14px;
  flex-wrap: wrap;
}
.brand {
  font-family: 'Space Grotesk', sans-serif;
  font-weight: 700;
  font-size: 1.25rem;
  color: var(--ink);
  display: flex;
  align-items: center;
  gap: 8px;
}
.brand-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: var(--cheap);
  display: inline-block;
}
.nav { display: flex; gap: 18px; font-size: 0.9rem; }
.nav a { color: var(--muted); }
.nav a:hover { color: var(--ink); }

.hero { padding: 30px 0 22px; border-bottom: 1px solid var(--border); }
.hero h1 { font-size: clamp(1.75rem, 3.4vw, 2.55rem); margin: 0 0 10px; }
.hero p.lead { color: var(--muted); margin: 0; max-width: 70ch; }

.controls-panel {
  margin-top: 20px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 16px;
  display: grid;
  grid-template-columns: 1.5fr 1fr 1fr;
  gap: 12px;
}
@media (max-width: 760px) {
  .controls-panel { grid-template-columns: 1fr; }
}
.ctrl label {
  display: block;
  font-size: 0.78rem;
  color: var(--muted);
  margin-bottom: 5px;
  font-weight: 600;
}
.ctrl input, .ctrl select {
  width: 100%;
  padding: 10px 12px;
  border-radius: 7px;
  border: 1px solid var(--border);
  background: var(--bg);
  color: var(--ink);
  font-size: 0.95rem;
}

.fuel-tabs {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin: 18px 0 14px;
}
.fuel-btn {
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--muted);
  padding: 8px 14px;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.88rem;
  cursor: pointer;
}
.fuel-btn.active {
  background: var(--cheap);
  color: #052E16;
  border-color: var(--cheap);
}

.kpi-strip {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
  margin: 18px 0;
}
@media (max-width: 700px) {
  .kpi-strip { grid-template-columns: repeat(2, 1fr); }
}
.kpi {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 14px;
}
.kpi .lbl { font-size: 0.78rem; color: var(--muted); }
.kpi .val { font-size: 1.45rem; font-weight: 700; margin-top: 3px; }

.stations-list {
  display: grid;
  gap: 12px;
}
.station-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 16px;
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 14px;
  align-items: center;
}
@media (max-width: 620px) {
  .station-card { grid-template-columns: 1fr; }
}
.station-brand { font-size: 1.08rem; font-weight: 700; }
.station-addr { font-size: 0.88rem; color: var(--muted); margin-top: 3px; }
.station-meta { font-size: 0.8rem; color: var(--muted); margin-top: 6px; display: flex; gap: 12px; flex-wrap: wrap; }
.price-box { text-align: right; }
@media (max-width: 620px) {
  .price-box { text-align: left; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px; }
}
.price-val { font-size: 1.65rem; font-weight: 700; }
.badge {
  display: inline-block;
  padding: 3px 9px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 600;
}
.badge-cheap { background: var(--cheap-bg); color: var(--cheap); }
.badge-mid { background: var(--mid-bg); color: var(--mid); }
.badge-high { background: var(--high-bg); color: var(--high); }

.btn-maps {
  display: inline-block;
  margin-top: 8px;
  padding: 6px 11px;
  border-radius: 6px;
  background: var(--surface-2);
  border: 1px solid var(--border);
  color: var(--ink);
  font-size: 0.82rem;
  font-weight: 600;
}
.btn-maps:hover { border-color: #38BDF8; text-decoration: none; }

.search-results {
  margin-top: 14px;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 10px;
}
.muni-link {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 11px 14px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  color: var(--ink);
  font-size: 0.9rem;
}
.muni-link:hover { border-color: var(--cheap); text-decoration: none; }

.breadcrumbs {
  font-size: 0.84rem;
  color: var(--muted);
  padding: 16px 0 4px;
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}
footer {
  margin-top: 44px;
  border-top: 1px solid var(--border);
  padding: 24px 0 36px;
  color: var(--muted);
  font-size: 0.84rem;
}
"""

JS_GASOLINA = """(function () {
  var fuelKey = 'g95';
  var litros = 50;

  var fuelBtns = document.querySelectorAll('.fuel-btn');
  var litrosInput = document.getElementById('calc-litros');
  var searchInput = document.getElementById('search-muni');
  var searchBox = document.getElementById('search-results-box');

  function fmt(v) {
    return Number(v).toFixed(3).replace('.', ',');
  }
  function fmtEur(v) {
    return Number(v).toFixed(2).replace('.', ',') + ' €';
  }

  function actualizarTarjetas() {
    var cards = document.querySelectorAll('.station-card');
    if (!cards.length) return;
    var container = cards[0].parentElement;
    var arr = Array.prototype.slice.call(cards);

    var mediaEl = document.getElementById('media-ref');
    var mediaRef = mediaEl ? parseFloat(mediaEl.dataset[fuelKey] || '0') : 0;

    arr.forEach(function (card) {
      var p = parseFloat(card.dataset[fuelKey] || '0');
      var priceEl = card.querySelector('.price-val');
      var diffEl = card.querySelector('.diff-badge');
      if (p > 0) {
        card.style.display = '';
        if (priceEl) priceEl.textContent = fmt(p) + ' €/L';
        if (diffEl && mediaRef > 0) {
          var diff = p - mediaRef;
          var ahorro = Math.abs(diff) * litros;
          if (diff <= -0.01) {
            diffEl.className = 'badge badge-cheap diff-badge';
            diffEl.textContent = fmt(diff) + ' €/L · Ahorras ' + fmtEur(ahorro);
          } else if (diff <= 0.03) {
            diffEl.className = 'badge badge-mid diff-badge';
            diffEl.textContent = (diff >= 0 ? '+' : '') + fmt(diff) + ' €/L vs media';
          } else {
            diffEl.className = 'badge badge-high diff-badge';
            diffEl.textContent = '+' + fmt(diff) + ' €/L (+' + fmtEur(ahorro) + ')';
          }
        }
      } else {
        card.style.display = 'none';
      }
    });

    arr.sort(function (a, b) {
      var pa = parseFloat(a.dataset[fuelKey] || '99');
      var pb = parseFloat(b.dataset[fuelKey] || '99');
      return (pa || 99) - (pb || 99);
    });
    arr.forEach(function (c) { container.appendChild(c); });

    var mediaValEl = document.getElementById('kpi-media-val');
    if (mediaValEl && mediaRef > 0) mediaValEl.textContent = fmt(mediaRef) + ' €/L';
  }

  fuelBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      fuelBtns.forEach(function (b) { b.classList.remove('active'); });
      btn.classList.add('active');
      fuelKey = btn.dataset.fuel || 'g95';
      actualizarTarjetas();
      if (window._renderSearch) window._renderSearch();
    });
  });

  if (litrosInput) {
    litrosInput.addEventListener('input', function () {
      var v = parseFloat(litrosInput.value || '50');
      litros = isNaN(v) ? 50 : Math.max(1, Math.min(200, v));
      actualizarTarjetas();
    });
  }

  if (searchInput && searchBox) {
    var indice = null;
    fetch('data/indice_municipios.json')
      .then(function (r) { return r.json(); })
      .then(function (data) { indice = data; renderSearch(); })
      .catch(function () {});

    function renderSearch() {
      if (!indice) return;
      var q = (searchInput.value || '').toLowerCase().trim();
      var matches = [];
      for (var i = 0; i < indice.length; i++) {
        var m = indice[i];
        if (!q || m.n.toLowerCase().indexOf(q) !== -1 || m.p.toLowerCase().indexOf(q) !== -1 || m.cp.indexOf(q) !== -1) {
          if (m[fuelKey] > 0) matches.push(m);
        }
      }
      matches.sort(function (a, b) { return (a[fuelKey] || 99) - (b[fuelKey] || 99); });
      var top = matches.slice(0, 18);
      if (!top.length) {
        searchBox.innerHTML = '<div style="color:var(--muted);">No se encontraron municipios con ese criterio.</div>';
        return;
      }
      searchBox.innerHTML = top.map(function (m) {
        return '<a class="muni-link" href="municipio/' + m.s + '.html">' +
          '<span><strong>' + m.n + '</strong> <span style="color:var(--muted);font-size:0.8rem;">(' + m.p + ')</span></span>' +
          '<span class="mono" style="color:var(--cheap);font-weight:700;">' + fmt(m[fuelKey]) + ' €/L</span></a>';
      }).join('');
    }
    window._renderSearch = renderSearch;
    searchInput.addEventListener('input', renderSearch);
  }

  actualizarTarjetas();
})();
"""


def slugify(texto: str) -> str:
    txt = unicodedata.normalize("NFKD", texto or "")
    txt = "".join(c for c in txt if not unicodedata.combining(c))
    txt = txt.lower().strip()
    txt = re.sub(r"[^a-z0-9]+", "-", txt)
    return txt.strip("-") or "sin-nombre"


def parse_float(val: str) -> float:
    if not val:
        return 0.0
    try:
        return float(str(val).replace(",", ".").strip())
    except ValueError:
        return 0.0


def fmt_p(val: float) -> str:
    return f"{val:.3f}".replace(".", ",")


def head_html(title: str, desc: str, canonical: str, prefix: str = "", json_ld_list: list = None) -> str:
    ld_scripts = ""
    for obj in (json_ld_list or []):
        ld_scripts += f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>\n'
    return f"""<!DOCTYPE html>
<html lang="es-ES">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{html.escape(canonical)}">
  <meta property="og:locale" content="es_ES">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:url" content="{html.escape(canonical)}">
  <meta property="og:site_name" content="GasolineraHoy España">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}assets/style.css">
  {ld_scripts}
</head>"""


def topbar_html(prefix: str = "") -> str:
    return f"""<header class="topbar">
  <div class="wrap topbar-inner">
    <a class="brand" href="{prefix}index.html"><span class="brand-dot"></span> GasolineraHoy</a>
    <nav class="nav" aria-label="Navegación principal">
      <a href="{prefix}index.html#buscador">Buscador</a>
      <a href="{prefix}index.html#ranking">Ranking nacional</a>
      <a href="{prefix}index.html#provincias">50 Provincias</a>
    </nav>
  </div>
</header>"""


def render_station_card(st: dict, media_ref: float) -> str:
    p = st["g95"] or st["gasoleo"] or st["g98"] or st["glp"]
    diff = (p - media_ref) if (p > 0 and media_ref > 0) else 0.0
    if diff <= -0.01:
        badge_cls = "badge-cheap"
        badge_txt = f"{fmt_p(diff)} €/L · Ahorras {abs(diff)*50:.2f} €".replace(".", ",")
    elif diff <= 0.03:
        badge_cls = "badge-mid"
        badge_txt = f"{'+' if diff >= 0 else ''}{fmt_p(diff)} €/L vs media"
    else:
        badge_cls = "badge-high"
        badge_txt = f"+{fmt_p(diff)} €/L"

    lat = st["lat"].replace(",", ".")
    lon = st["lon"].replace(",", ".")
    maps_url = f"https://www.google.com/maps/search/?api=1&query={lat},{lon}" if (lat and lon) else "#"
    return f"""<article class="station-card" data-g95="{st['g95']:.3f}" data-gasoleo="{st['gasoleo']:.3f}" data-g98="{st['g98']:.3f}" data-glp="{st['glp']:.3f}">
  <div>
    <div class="station-brand">{html.escape(st['rotulo'])}</div>
    <div class="station-addr">{html.escape(st['direccion'])} · {html.escape(st['cp'])} {html.escape(st['municipio'])} ({html.escape(st['provincia'])})</div>
    <div class="station-meta">
      <span>Horario: {html.escape(st['horario'])}</span>
      <span>95: <strong class="mono">{fmt_p(st['g95']) if st['g95'] else '—'}</strong></span>
      <span>Diésel: <strong class="mono">{fmt_p(st['gasoleo']) if st['gasoleo'] else '—'}</strong></span>
      <span>98: <strong class="mono">{fmt_p(st['g98']) if st['g98'] else '—'}</strong></span>
    </div>
  </div>
  <div class="price-box">
    <div class="price-val mono">{fmt_p(p)} €/L</div>
    <div><span class="badge {badge_cls} diff-badge">{badge_txt}</span></div>
    <a class="btn-maps" href="{maps_url}" target="_blank" rel="noopener noreferrer">Cómo llegar (Maps)</a>
  </div>
</article>"""


def fuel_controls_html(medias: dict, show_search: bool = False) -> str:
    search_field = ""
    if show_search:
        search_field = """<div class="ctrl">
      <label for="search-muni">Buscar municipio o código postal</label>
      <input id="search-muni" type="search" placeholder="Ej: Madrid, Navalcarnero, 28600, Valencia...">
    </div>"""
    return f"""<div id="media-ref" data-g95="{medias['g95']:.3f}" data-gasoleo="{medias['gasoleo']:.3f}" data-g98="{medias['g98']:.3f}" data-glp="{medias['glp']:.3f}"></div>
  <div class="fuel-tabs" role="tablist" aria-label="Seleccionar carburante">
    <button type="button" class="fuel-btn active" data-fuel="g95">Gasolina 95 E5</button>
    <button type="button" class="fuel-btn" data-fuel="gasoleo">Gasóleo A</button>
    <button type="button" class="fuel-btn" data-fuel="g98">Gasolina 98 E5</button>
    <button type="button" class="fuel-btn" data-fuel="glp">GLP (Autogás)</button>
  </div>
  <div class="controls-panel" style="{'grid-template-columns: 2fr 1fr;' if show_search else 'grid-template-columns: 1fr; max-width:340px;'}">
    {search_field}
    <div class="ctrl">
      <label for="calc-litros">Tamaño de depósito (litros)</label>
      <input id="calc-litros" type="number" min="10" max="150" value="50">
    </div>
  </div>"""


def generar_sitio(datos: dict):
    lista_raw = datos.get("ListaEESSPrecio", [])
    fecha_api = datos.get("Fecha") or datetime.now().strftime("%d/%m/%Y %H:%M")

    estaciones = []
    for row in lista_raw:
        prov = (row.get("Provincia") or "").strip().title()
        muni = (row.get("Municipio") or "").strip().title()
        if not prov or not muni:
            continue
        g95 = parse_float(row.get("Precio Gasolina 95 E5", ""))
        gasoleo = parse_float(row.get("Precio Gasoleo A", ""))
        g98 = parse_float(row.get("Precio Gasolina 98 E5", ""))
        glp = parse_float(row.get("Precio Gases licuados del petróleo", ""))
        if not (g95 or gasoleo or g98 or glp):
            continue
        estaciones.append({
            "id": row.get("IDEESS", ""),
            "rotulo": (row.get("Rótulo") or "Estación de Servicio").strip(),
            "direccion": (row.get("Dirección") or "").strip().title(),
            "cp": (row.get("C.P.") or "").strip(),
            "horario": (row.get("Horario") or "Consultar").strip(),
            "lat": (row.get("Latitud") or "").strip(),
            "lon": (row.get("Longitud (WGS84)") or "").strip(),
            "municipio": muni,
            "slug_muni": slugify(muni),
            "provincia": prov,
            "slug_prov": slugify(prov),
            "g95": g95,
            "gasoleo": gasoleo,
            "g98": g98,
            "glp": glp,
        })

    def calcular_medias(sublista):
        res = {}
        for k, _, _ in COMBUSTIBLES:
            vals = [x[k] for x in sublista if x[k] > 0]
            res[k] = round(sum(vals) / len(vals), 3) if vals else 0.0
        return res

    medias_nac = calcular_medias(estaciones)

    por_prov = {}
    por_muni = {}
    for st in estaciones:
        por_prov.setdefault(st["slug_prov"], {"nombre": st["provincia"], "estaciones": []})["estaciones"].append(st)
        por_muni.setdefault(st["slug_muni"], {
            "nombre": st["municipio"],
            "provincia": st["provincia"],
            "slug_prov": st["slug_prov"],
            "cps": set(),
            "estaciones": [],
        })
        por_muni[st["slug_muni"]]["estaciones"].append(st)
        if st["cp"]:
            por_muni[st["slug_muni"]]["cps"].add(st["cp"])

    # Seleccionar 50 provincias (ordenadas por nº de estaciones)
    top_provincias = sorted(por_prov.items(), key=lambda kv: -len(kv[1]["estaciones"]))[:50]
    slugs_prov_validos = {k for k, _ in top_provincias}

    # Seleccionar 250 municipios (priorizando los solicitados + mayor nº de estaciones)
    munis_ordenados = sorted(
        por_muni.items(),
        key=lambda kv: (0 if kv[0] in MUNICIPIOS_PRIORITARIOS else 1, -len(kv[1]["estaciones"])),
    )
    top_municipios = munis_ordenados[:250]
    slugs_muni_validos = {k for k, _ in top_municipios}

    os.makedirs(os.path.join(OUT_DIR, "assets"), exist_ok=True)
    os.makedirs(os.path.join(OUT_DIR, "data"), exist_ok=True)
    os.makedirs(os.path.join(OUT_DIR, "provincia"), exist_ok=True)
    os.makedirs(os.path.join(OUT_DIR, "municipio"), exist_ok=True)

    with open(os.path.join(OUT_DIR, "assets", "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS_CARRETERA)
    with open(os.path.join(OUT_DIR, "assets", "app.js"), "w", encoding="utf-8") as f:
        f.write(JS_GASOLINA)

    # Índice ligero de los 250 municipios para búsqueda instantánea en portada
    indice_muni = []
    for slug_m, info in top_municipios:
        ests = info["estaciones"]
        g95_min = min((x["g95"] for x in ests if x["g95"] > 0), default=0.0)
        die_min = min((x["gasoleo"] for x in ests if x["gasoleo"] > 0), default=0.0)
        g98_min = min((x["g98"] for x in ests if x["g98"] > 0), default=0.0)
        glp_min = min((x["glp"] for x in ests if x["glp"] > 0), default=0.0)
        indice_muni.append({
            "s": slug_m,
            "n": info["nombre"],
            "p": info["provincia"],
            "cp": " ".join(sorted(info["cps"])[:5]),
            "g95": g95_min,
            "gasoleo": die_min,
            "g98": g98_min,
            "glp": glp_min,
        })
    with open(os.path.join(OUT_DIR, "data", "indice_municipios.json"), "w", encoding="utf-8") as f:
        json.dump(indice_muni, f, ensure_ascii=False)

    urls = [f"{BASE_URL}/"]

    # Páginas de 50 provincias
    for slug_p, p_info in top_provincias:
        ests = p_info["estaciones"]
        medias_p = calcular_medias(ests)
        top_ests = sorted(
            [x for x in ests if x["g95"] > 0 or x["gasoleo"] > 0],
            key=lambda x: x["g95"] or x["gasoleo"] or 99,
        )[:25]
        cards_html = "".join(render_station_card(st, medias_p["g95"] or medias_nac["g95"]) for st in top_ests)

        munis_prov = [
            (sm, mi) for sm, mi in top_municipios if mi["slug_prov"] == slug_p
        ][:24]
        links_munis = "".join(
            f'<a class="muni-link" href="../municipio/{sm}.html"><span>{html.escape(mi["nombre"])}</span><span class="mono" style="color:var(--cheap);">{len(mi["estaciones"])} est.</span></a>'
            for sm, mi in munis_prov
        )

        canon = f"{BASE_URL}/provincia/{slug_p}.html"
        titulo = f"Gasolineras más baratas en {p_info['nombre']} hoy ({fecha_api[:10]})"
        desc = f"Ranking actualizado de gasolineras baratas en la provincia de {p_info['nombre']}. Gasolina 95 media: {fmt_p(medias_p['g95'])} €/L."
        ld_bc = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{BASE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": p_info["nombre"], "item": canon},
            ],
        }
        html_p = f"""{head_html(titulo, desc, canon, prefix="../", json_ld_list=[ld_bc])}
<body>
{topbar_html(prefix="../")}
<main class="wrap">
  <nav class="breadcrumbs"><a href="../index.html">España</a> / <span>{html.escape(p_info['nombre'])}</span></nav>
  <section class="hero" style="padding-top:12px;">
    <h1>Gasolineras más baratas en {html.escape(p_info['nombre'])}</h1>
    <p class="lead">Precios oficiales del Ministerio actualizados ({html.escape(fecha_api)}). Compara estaciones y calcula tu ahorro por depósito.</p>
    {fuel_controls_html(medias_p, show_search=False)}
    <div class="kpi-strip">
      <div class="kpi"><div class="lbl">Media provincial</div><div class="val mono" id="kpi-media-val">{fmt_p(medias_p['g95'])} €/L</div></div>
      <div class="kpi"><div class="lbl">Estaciones activas</div><div class="val mono">{len(ests)}</div></div>
      <div class="kpi"><div class="lbl">Media nacional 95</div><div class="val mono">{fmt_p(medias_nac['g95'])} €/L</div></div>
      <div class="kpi"><div class="lbl">Media nacional Diésel</div><div class="val mono">{fmt_p(medias_nac['gasoleo'])} €/L</div></div>
    </div>
  </section>
  <section style="margin-top:20px;">
    <h2>Top estaciones más económicas en {html.escape(p_info['nombre'])}</h2>
    <div class="stations-list">{cards_html}</div>
  </section>
  {f'<section style="margin-top:32px;"><h2>Municipios en {html.escape(p_info["nombre"])}</h2><div class="search-results">{links_munis}</div></section>' if links_munis else ''}
</main>
<footer><div class="wrap">GasolineraHoy · Datos oficiales MITECO ({html.escape(fecha_api)}). <a href="../index.html">Volver al mapa nacional</a><div class="gh-footer-links"><a href="../aviso-legal.html">Aviso Legal</a><a href="../privacidad.html">Privacidad</a><a href="../cookies.html">Cookies</a><a href="../contacto.html">Contacto</a></div></div></footer>
<div id="ghCookieBanner" class="gh-cookie-banner" hidden><span>Usamos cookies técnicas y de analítica/AdSense para mejorar tu experiencia. <a href="../cookies.html">Política de Cookies</a></span><div style="display:flex;gap:8px;"><button type="button" class="fuel-btn active" onclick="setGhCookie('accepted')">Aceptar</button><button type="button" class="fuel-btn" onclick="setGhCookie('rejected')">Rechazar</button></div></div>
<script src="../assets/app.js"></script>
</body></html>"""
        with open(os.path.join(OUT_DIR, "provincia", f"{slug_p}.html"), "w", encoding="utf-8") as f:
            f.write(html_p)
        urls.append(canon)

    # Páginas de 250 municipios
    for slug_m, m_info in top_municipios:
        ests = m_info["estaciones"]
        prov_ests = por_prov[m_info["slug_prov"]]["estaciones"]
        medias_p = calcular_medias(prov_ests)
        top_ests = sorted(
            [x for x in ests if x["g95"] > 0 or x["gasoleo"] > 0 or x["g98"] > 0 or x["glp"] > 0],
            key=lambda x: x["g95"] or x["gasoleo"] or x["g98"] or x["glp"] or 99,
        )[:30]
        cards_html = "".join(render_station_card(st, medias_p["g95"] or medias_nac["g95"]) for st in top_ests)

        cercanos = [
            (sm, mi) for sm, mi in top_municipios
            if mi["slug_prov"] == m_info["slug_prov"] and sm != slug_m
        ][:12]
        links_cercanos = "".join(
            f'<a class="muni-link" href="{sm}.html"><span>{html.escape(mi["nombre"])}</span><span class="mono" style="color:var(--cheap);">{len(mi["estaciones"])} est.</span></a>'
            for sm, mi in cercanos
        )

        canon = f"{BASE_URL}/municipio/{slug_m}.html"
        titulo = f"Gasolineras baratas en {m_info['nombre']} ({m_info['provincia']}) hoy"
        desc = f"Encuentra la gasolina 95 y gasóleo A más baratos hoy en {m_info['nombre']}. Direcciones, horarios, comparativa provincial y ruta en Google Maps."
        prov_link = f'<a href="../provincia/{m_info["slug_prov"]}.html">{html.escape(m_info["provincia"])}</a>' if m_info["slug_prov"] in slugs_prov_validos else html.escape(m_info["provincia"])
        ld_bc = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{BASE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": m_info["provincia"], "item": f"{BASE_URL}/provincia/{m_info['slug_prov']}.html"},
                {"@type": "ListItem", "position": 3, "name": m_info["nombre"], "item": canon},
            ],
        }
        ld_faq = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [{
                "@type": "Question",
                "name": f"¿Cuál es la gasolinera más barata en {m_info['nombre']} hoy?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": f"Según el último boletín oficial ({fecha_api}), la estación más económica de {m_info['nombre']} es {top_ests[0]['rotulo']} en {top_ests[0]['direccion']}." if top_ests else "Consulta el listado actualizado.",
                },
            }],
        }
        html_m = f"""{head_html(titulo, desc, canon, prefix="../", json_ld_list=[ld_bc, ld_faq])}
<body>
{topbar_html(prefix="../")}
<main class="wrap">
  <nav class="breadcrumbs"><a href="../index.html">España</a> / {prov_link} / <span>{html.escape(m_info['nombre'])}</span></nav>
  <section class="hero" style="padding-top:12px;">
    <h1>Gasolineras más baratas en {html.escape(m_info['nombre'])}</h1>
    <p class="lead">Comparativa en tiempo real frente a la media de {html.escape(m_info['provincia'])} ({html.escape(fecha_api)}).</p>
    {fuel_controls_html(medias_p, show_search=False)}
    <div class="kpi-strip">
      <div class="kpi"><div class="lbl">Media {html.escape(m_info['provincia'])}</div><div class="val mono" id="kpi-media-val">{fmt_p(medias_p['g95'])} €/L</div></div>
      <div class="kpi"><div class="lbl">Estaciones en {html.escape(m_info['nombre'])}</div><div class="val mono">{len(ests)}</div></div>
      <div class="kpi"><div class="lbl">Media nacional 95</div><div class="val mono">{fmt_p(medias_nac['g95'])} €/L</div></div>
      <div class="kpi"><div class="lbl">Media nacional Diésel</div><div class="val mono">{fmt_p(medias_nac['gasoleo'])} €/L</div></div>
    </div>
  </section>
  <section style="margin-top:20px;">
    <h2>Estaciones ordenadas por precio</h2>
    <div class="stations-list">{cards_html}</div>
  </section>
  {f'<section style="margin-top:32px;"><h2>Municipios cercanos en {html.escape(m_info["provincia"])}</h2><div class="search-results">{links_cercanos}</div></section>' if links_cercanos else ''}
</main>
<footer><div class="wrap">GasolineraHoy · Datos oficiales MITECO ({html.escape(fecha_api)}). <a href="../index.html">Buscador nacional</a><div class="gh-footer-links"><a href="../aviso-legal.html">Aviso Legal</a><a href="../privacidad.html">Privacidad</a><a href="../cookies.html">Cookies</a><a href="../contacto.html">Contacto</a></div></div></footer>
<div id="ghCookieBanner" class="gh-cookie-banner" hidden><span>Usamos cookies técnicas y de analítica/AdSense para mejorar tu experiencia. <a href="../cookies.html">Política de Cookies</a></span><div style="display:flex;gap:8px;"><button type="button" class="fuel-btn active" onclick="setGhCookie('accepted')">Aceptar</button><button type="button" class="fuel-btn" onclick="setGhCookie('rejected')">Rechazar</button></div></div>
<script src="../assets/app.js"></script>
</body></html>"""
        with open(os.path.join(OUT_DIR, "municipio", f"{slug_m}.html"), "w", encoding="utf-8") as f:
            f.write(html_m)
        urls.append(canon)

    # Portada nacional
    top_nacional = sorted(
        [x for x in estaciones if x["g95"] > 0.8],
        key=lambda x: x["g95"],
    )[:20]
    cards_nac = "".join(render_station_card(st, medias_nac["g95"]) for st in top_nacional)
    links_prov_html = "".join(
        f'<a class="muni-link" href="provincia/{sp}.html"><span>{html.escape(pi["nombre"])}</span><span class="mono" style="color:var(--cheap);">{len(pi["estaciones"])} est.</span></a>'
        for sp, pi in top_provincias
    )

    ld_app = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "GasolineraHoy España",
        "url": f"{BASE_URL}/",
        "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "Web",
        "inLanguage": "es-ES",
    }
    p95 = fmt_p(medias_nac["g95"])
    pdiesel = fmt_p(medias_nac["gasoleo"])
    pglp = fmt_p(medias_nac["glp"])
    p_plenoil = fmt_p(max(0.95, medias_nac["g95"] - 0.14))
    p_ballenoil = fmt_p(max(0.95, medias_nac["g95"] - 0.12))
    p_repsol = fmt_p(medias_nac["g95"])
    p_cepsa = fmt_p(medias_nac["g95"] + 0.02)
    p_galp = fmt_p(max(0.95, medias_nac["g95"] - 0.06))

    home_head = head_html(
        "Gasolineras más baratas en España hoy · Precios en tiempo real",
        "Buscador de gasolineras baratas en España con datos oficiales del Ministerio. Gasolina 95, Gasóleo A, 98 y GLP por municipio y provincia.",
        f"{BASE_URL}/",
        prefix="",
        json_ld_list=[ld_app],
    ).replace(
        "</head>",
        '<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@700;800&display=swap" rel="stylesheet">\n</head>',
        1,
    )

    html_home = f"""{home_head}
<body>
<div id="grMapTooltip" class="gr-map-tooltip" hidden>Ir a gasolinera</div>
<section class="gr-hero-wrap" aria-label="Comparador interactivo de gasolineras">
  <div id="grMapBg" class="gr-map-bg">
    <svg class="gr-map-svg" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
      <defs>
        <pattern id="grParkDots" width="12" height="12" patternUnits="userSpaceOnUse">
          <circle cx="3" cy="3" r="1.1" fill="#C4CEB2" />
        </pattern>
      </defs>
      <rect width="1200" height="700" fill="#F4F0E8" />
      <!-- Bloques de ciudad -->
      <g fill="#EFE8DC">
        <rect x="40" y="30" width="170" height="105" rx="10" />
        <rect x="260" y="30" width="210" height="105" rx="10" />
        <rect x="520" y="30" width="220" height="105" rx="10" />
        <rect x="790" y="30" width="260" height="105" rx="10" />
        <rect x="40" y="190" width="170" height="140" rx="10" />
        <rect x="260" y="190" width="140" height="140" rx="10" />
        <rect x="450" y="190" width="290" height="105" rx="10" />
        <rect x="790" y="190" width="160" height="140" rx="10" />
        <rect x="1000" y="190" width="160" height="140" rx="10" />
        <rect x="40" y="385" width="210" height="145" rx="10" />
        <rect x="300" y="385" width="220" height="145" rx="10" />
        <rect x="570" y="385" width="210" height="145" rx="10" />
        <rect x="830" y="385" width="240" height="145" rx="10" />
      </g>
      <!-- Parques -->
      <rect x="260" y="190" width="140" height="140" rx="14" fill="#E1E6D3" />
      <rect x="260" y="190" width="140" height="140" rx="14" fill="url(#grParkDots)" />
      <rect x="830" y="385" width="240" height="145" rx="14" fill="#E1E6D3" />
      <rect x="830" y="385" width="240" height="145" rx="14" fill="url(#grParkDots)" />
      <!-- Río curvo -->
      <path d="M -40 590 Q 320 510 640 600 T 1260 540" fill="none" stroke="#DCE5E9" stroke-width="58" stroke-linecap="round" />
      <!-- Avenidas -->
      <g stroke="#FFFFFF" stroke-linecap="round">
        <line x1="0" y1="160" x2="1200" y2="160" stroke-width="22" />
        <line x1="0" y1="355" x2="1200" y2="355" stroke-width="24" />
        <line x1="0" y1="560" x2="1200" y2="560" stroke-width="18" />
        <line x1="235" y1="0" x2="235" y2="700" stroke-width="20" />
        <line x1="425" y1="0" x2="425" y2="700" stroke-width="18" />
        <line x1="765" y1="0" x2="765" y2="700" stroke-width="22" />
      </g>
      <!-- Nombres de vías españolas -->
      <g fill="#9CA3AF" font-family="Inter,sans-serif" font-size="11" font-weight="700" letter-spacing="1.4">
        <text x="110" y="164">GRAN VÍA</text>
        <text x="530" y="359">PASEO DE LA CASTELLANA</text>
        <text x="840" y="164">AV. DIAGONAL</text>
        <text x="239" y="480" transform="rotate(-90 239 480)">M-30 SUR</text>
        <text x="769" y="290" transform="rotate(-90 769 290)">AV. CONSTITUCIÓN</text>
      </g>
      <!-- Coches en movimiento (requestAnimationFrame) -->
      <g id="grCarsLayer"></g>
      <!-- Ruta punteada y banderín al hacer clic -->
      <line id="grRouteLine" x1="600" y1="350" x2="600" y2="350" stroke="#F6B51E" stroke-width="4" stroke-dasharray="8 6" opacity="0" />
      <g id="grFlagGroup" transform="translate(600,350)" opacity="0">
        <circle cx="0" cy="0" r="6" fill="#F6B51E" stroke="#14161B" stroke-width="2" />
        <rect x="8" y="-32" width="128" height="26" rx="13" fill="#FFFFFF" stroke="#14161B" stroke-width="1.4" />
        <text id="grFlagText" x="72" y="-15" text-anchor="middle" font-family="JetBrains Mono,monospace" font-size="11" font-weight="700" fill="#14161B">{p_plenoil} €/L · 3 min</text>
      </g>
    </svg>
  </div>

  <div class="gr-nav-shell">
    <header class="gr-nav-pill">
      <a class="gr-logo" href="index.html">
        <span class="gr-logo-badge">G</span>
        <span>GasolineraHoy</span>
      </a>
      <nav class="gr-nav-links" aria-label="Navegación principal">
        <a class="active" href="#buscador"><span class="gr-nav-dot"></span> Buscador</a>
        <a href="#ranking">Ranking nacional</a>
        <a href="#provincias">50 Provincias</a>
      </nav>
      <a class="gr-nav-btn" href="#buscador">Comparar ahora <span class="gr-arrow">→</span></a>
    </header>
  </div>

  <div class="gr-grid">
    <div>
      <div class="gr-live-pill">
        <span class="gr-pulse-dot"></span>
        <span class="gr-live-tag">EN VIVO</span>
        <span><strong id="grStationCount" data-target="{len(estaciones)}">{len(estaciones)}</strong> estaciones activas</span>
      </div>
      <h1 class="gr-h1">
        Ahorra en cada repostaje,
        <span id="grRotate" class="gr-h1-accent">en tu ruta.</span>
      </h1>
      <p class="gr-sub">Precios oficiales del Ministerio para la Transición Ecológica actualizados ({html.escape(fecha_api)}). Haz clic en el mapa para trazar ruta o compara tu municipio abajo.</p>
      <div class="gr-actions">
        <a class="gr-btn-primary" href="#buscador">Buscar gasolinera barata <span>→</span></a>
        <a class="gr-btn-secondary" href="#provincias">Ver 50 provincias</a>
      </div>
    </div>

    <div class="gr-iphone" aria-label="Vista previa móvil del comparador">
      <div class="gr-iphone-screen">
        <div class="gr-status-bar">
          <span>9:41</span>
          <div class="gr-island"></div>
          <span>5G</span>
        </div>
        <div class="gr-lens-window">
          <svg class="gr-lens-svg" viewBox="0 0 400 260" aria-hidden="true">
            <rect width="400" height="260" fill="#ECE6DA" />
            <rect x="20" y="20" width="95" height="65" rx="8" fill="#E1D9C8" />
            <rect x="140" y="20" width="110" height="65" rx="8" fill="#D7E4C4" />
            <rect x="275" y="20" width="105" height="65" rx="8" fill="#E1D9C8" />
            <path d="M -10 215 Q 160 170 410 210" fill="none" stroke="#C3D9E4" stroke-width="26" />
            <line x1="0" y1="105" x2="400" y2="105" stroke="#FFFFFF" stroke-width="14" />
            <line x1="125" y1="0" x2="125" y2="260" stroke="#FFFFFF" stroke-width="14" />
            <line x1="262" y1="0" x2="262" y2="260" stroke="#FFFFFF" stroke-width="14" />
            <line x1="125" y1="105" x2="262" y2="105" stroke="#F6B51E" stroke-width="4" stroke-dasharray="6 4" />
          </svg>
          <div id="grLensPin" class="gr-lens-pin">Plenoil · {p_plenoil} €/L · 3 min</div>
          <button type="button" class="gr-lens-chip active" data-brand="Plenoil" data-price="{p_plenoil}" style="left:14%;top:22%;">Plenoil · {p_plenoil}€</button>
          <button type="button" class="gr-lens-chip" data-brand="Ballenoil" data-price="{p_ballenoil}" style="right:10%;top:24%;">Ballenoil · {p_ballenoil}€</button>
          <button type="button" class="gr-lens-chip" data-brand="Repsol" data-price="{p_repsol}" style="left:12%;bottom:18%;">Repsol · {p_repsol}€</button>
          <button type="button" class="gr-lens-chip" data-brand="Cepsa" data-price="{p_cepsa}" style="right:12%;bottom:20%;">Cepsa · {p_cepsa}€</button>
        </div>
        <div class="gr-sheet">
          <div class="gr-fuel-cards">
            <button type="button" class="gr-fuel-card active" data-fuel="g95">
              <div class="fn">Gasolina 95</div>
              <div class="fp mono">{p95} €</div>
            </button>
            <button type="button" class="gr-fuel-card" data-fuel="gasoleo">
              <div class="fn">Diésel A</div>
              <div class="fp mono">{pdiesel} €</div>
            </button>
            <button type="button" class="gr-fuel-card" data-fuel="glp">
              <div class="fn">GLP</div>
              <div class="fp mono">{pglp} €</div>
            </button>
          </div>
          <button id="grHoldBtn" type="button" class="gr-hold-btn">
            <span id="grHoldFill" class="gr-hold-fill"></span>
            <span class="gr-hold-label">🚗 Mantén para buscar chollo</span>
          </button>
        </div>
      </div>
    </div>
  </div>
</section>

<main class="wrap">
  <section class="hero" id="buscador">
    <h2>Buscador por municipio y calculadora de depósito</h2>
    <p class="lead">Media nacional Gasolina 95: <strong class="mono">{p95} €/L</strong> · Elige carburante, municipio o código postal y calcula el ahorro real.</p>
    {fuel_controls_html(medias_nac, show_search=True)}
    <div id="search-results-box" class="search-results"></div>
    <div class="kpi-strip">
      <div class="kpi"><div class="lbl">Media nacional</div><div class="val mono" id="kpi-media-val">{fmt_p(medias_nac['g95'])} €/L</div></div>
      <div class="kpi"><div class="lbl">Estaciones analizadas</div><div class="val mono">{len(estaciones)}</div></div>
      <div class="kpi"><div class="lbl">Provincias cubiertas</div><div class="val mono">{len(top_provincias)}</div></div>
      <div class="kpi"><div class="lbl">Municipios indexados</div><div class="val mono">{len(top_municipios)}</div></div>
    </div>
  </section>

  <section id="ranking" style="margin-top:24px;">
    <h2>Ranking nacional · Estaciones más baratas</h2>
    <div class="stations-list">{cards_nac}</div>
  </section>

  <section id="provincias" style="margin-top:36px;">
    <h2>Precios por provincia (50 provincias)</h2>
    <div class="search-results">{links_prov_html}</div>
  </section>
</main>
<footer><div class="wrap">GasolineraHoy España · Fuente oficial: Ministerio para la Transición Ecológica ({html.escape(fecha_api)}).<div class="gh-footer-links"><a href="aviso-legal.html">Aviso Legal</a><a href="privacidad.html">Privacidad</a><a href="cookies.html">Cookies</a><a href="contacto.html">Contacto</a></div></div></footer>
<div id="ghCookieBanner" class="gh-cookie-banner" hidden><span>Usamos cookies técnicas y de analítica/AdSense para mejorar tu experiencia. <a href="cookies.html">Política de Cookies</a></span><div style="display:flex;gap:8px;"><button type="button" class="fuel-btn active" onclick="setGhCookie('accepted')">Aceptar</button><button type="button" class="fuel-btn" onclick="setGhCookie('rejected')">Rechazar</button></div></div>
<script src="assets/app.js"></script>
</body></html>"""
    with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_home)

    # Páginas legales y de contacto
    legal_pages = {
        "aviso-legal.html": ("Aviso Legal", "<p>GasolineraHoy España muestra precios públicos de carburantes procedentes del Ministerio para la Transición Ecológica (MITECO) con carácter meramente informativo.</p><p>Contacto editorial: <a href='mailto:v3digitales@gmail.com'>v3digitales@gmail.com</a>.</p>"),
        "privacidad.html": ("Política de Privacidad", "<p>No almacenamos datos personales ni ubicación exacta en servidor. El mapa y el buscador operan en tu navegador.</p><p>Contacto: <a href='mailto:v3digitales@gmail.com'>v3digitales@gmail.com</a>.</p>"),
        "cookies.html": ("Política de Cookies", "<p>Utilizamos almacenamiento local (<code>localStorage</code>) para recordar tu consentimiento de cookies y preferencias de carburante, además de cookies técnicas/publicitarias si las aceptas.</p>"),
        "contacto.html": ("Contacto", "<p>Para reportar incidencias de precios o consultas comerciales escribe a <a href='mailto:v3digitales@gmail.com'>v3digitales@gmail.com</a>.</p>"),
    }
    for lfile, (ltitle, lbody) in legal_pages.items():
        lcanon = f"{BASE_URL}/{lfile}"
        lhtml = f"""{head_html(f"{ltitle} — GasolineraHoy España", f"{ltitle} de GasolineraHoy España.", lcanon, prefix="")}
<body>{topbar_html(prefix="")}
<main class="wrap" style="padding:30px 18px;">
  <section class="hero">
    <h1>{ltitle}</h1>
    {lbody}
    <p style="margin-top:20px;"><a href="index.html">← Volver al buscador nacional</a></p>
  </section>
</main>
<footer><div class="wrap">GasolineraHoy España · <a href="index.html">Inicio</a></div></footer>
</body></html>"""
        with open(os.path.join(OUT_DIR, lfile), "w", encoding="utf-8") as f:
            f.write(lhtml)
        urls.append(lcanon)

    with open(os.path.join(OUT_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")

    hoy = datetime.now().strftime("%Y-%m-%d")
    url_items = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{hoy}</lastmod><changefreq>hourly</changefreq></url>"
        for u in urls
    )
    with open(os.path.join(OUT_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{url_items}\n</urlset>\n"
        )

    print(f"[gasolinerahoy] Generadas {len(urls)} páginas HTML (1 portada + {len(top_provincias)} provincias + {len(top_municipios)} municipios) en {OUT_DIR}")


if __name__ == "__main__":
    with open(os.path.join(BASE_DIR, "cache_estaciones.json"), "r", encoding="utf-8") as f:
        generar_sitio(json.load(f))
