# -*- coding: utf-8 -*-
"""Generador estático de Programmatic SEO para gasolinerahoy (Vertical 2)."""
import html
import json
import os
import re
import unicodedata
from datetime import datetime
from urllib.parse import quote_plus

BASE_URL = "https://gasolinashoy.com"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("GASOLINERAHOY_OUT") or os.path.dirname(BASE_DIR)
ASSET_VER = "20261206v1"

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
  --bg: #F4F0E8;
  --surface: #FFFFFF;
  --surface-2: #F8F5EE;
  --border: rgba(20, 22, 27, 0.08);
  --ink: #14161B;
  --muted: #6B6F77;
  --accent: #F6B51E;
  --cheap: #166534;
  --cheap-bg: #DCFCE7;
  --mid: #9A6700;
  --mid-bg: #FDEFC8;
  --high: #991B1B;
  --high-bg: #FEE2E2;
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
  font-family: 'Inter Tight', 'Space Grotesk', 'Inter', sans-serif;
  letter-spacing: -0.02em;
  line-height: 1.18;
  color: var(--ink);
}
.mono {
  font-family: 'JetBrains Mono', ui-monospace, monospace;
  font-variant-numeric: tabular-nums;
}
a { color: #14161B; text-decoration: none; }
a:hover { text-decoration: underline; }
.wrap { max-width: 1140px; margin: 0 auto; padding: 0 18px; }

.hero { padding: 30px 0 22px; border-bottom: 1px solid var(--border); }
.hero h1 { font-size: clamp(1.75rem, 3.4vw, 2.55rem); margin: 0 0 10px; color: var(--ink); }
.hero p.lead { color: var(--muted); margin: 0; max-width: 70ch; }

.controls-panel {
  margin-top: 20px;
  background: #FFFFFF;
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 16px;
  padding: 18px;
  display: grid;
  grid-template-columns: 1.5fr 1fr 1fr;
  gap: 12px;
  box-shadow: 0 10px 28px -16px rgba(60, 45, 20, 0.25);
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
  border-radius: 10px;
  border: 1.5px solid rgba(20, 22, 27, 0.18);
  background: #FFFFFF;
  color: #14161B;
  font-size: 0.95rem;
}
.ctrl input:focus, .ctrl select:focus {
  outline: none;
  border-color: #F6B51E;
}

.fuel-tabs {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  margin: 18px 0 14px;
}
.fuel-btn {
  border: 1px solid rgba(20, 22, 27, 0.14);
  background: #FFFFFF;
  color: #14161B;
  padding: 9px 15px;
  border-radius: 10px;
  font-weight: 600;
  font-size: 0.88rem;
  cursor: pointer;
  transition: background 0.18s ease, border-color 0.18s ease;
}
.fuel-btn.active {
  background: #F6B51E;
  color: #14161B;
  font-weight: 700;
  border-color: #14161B;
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
  background: #FFFFFF;
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 16px;
  padding: 14px;
  box-shadow: 0 10px 28px -16px rgba(60, 45, 20, 0.25);
}
.kpi .lbl { font-size: 0.78rem; color: var(--muted); }
.kpi .val { font-size: 1.45rem; font-weight: 700; margin-top: 3px; color: #14161B; }

.stations-list {
  display: grid;
  gap: 12px;
}
.station-card {
  background: #FFFFFF;
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 16px;
  padding: 18px;
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 14px;
  align-items: center;
  box-shadow: 0 10px 28px -16px rgba(60, 45, 20, 0.25);
}
@media (max-width: 620px) {
  .station-card { grid-template-columns: 1fr; }
}
.station-brand { font-size: 1.08rem; font-weight: 700; color: #14161B; }
.station-addr { font-size: 0.88rem; color: var(--muted); margin-top: 3px; }
.station-meta { font-size: 0.8rem; color: var(--muted); margin-top: 6px; display: flex; gap: 12px; flex-wrap: wrap; }
.price-box { text-align: right; }
@media (max-width: 620px) {
  .price-box { text-align: left; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px; }
}
.price-val { font-size: 1.65rem; font-weight: 800; color: #14161B; }
.badge {
  display: inline-block;
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 700;
}
.badge-cheap { background: #DCFCE7; color: #166534; }
.badge-mid { background: #FDEFC8; color: #9A6700; }
.badge-high { background: #FEE2E2; color: #991B1B; }

.btn-maps {
  display: inline-block;
  margin-top: 8px;
  padding: 8px 14px;
  border-radius: 10px;
  background: #14161B;
  border: 1px solid #14161B;
  color: #FFFFFF;
  font-size: 0.82rem;
  font-weight: 700;
  transition: background 0.18s ease, color 0.18s ease;
}
.btn-maps:hover { background: #F6B51E; border-color: #F6B51E; color: #14161B; text-decoration: none; }

.search-row {
  display: flex;
  gap: 8px;
  align-items: stretch;
}
.search-row input {
  flex: 1;
  min-width: 0;
}
.btn-near-me {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 10px 13px;
  border-radius: 10px;
  border: 1.5px solid rgba(20, 22, 27, 0.18);
  background: #F8F5EE;
  color: #14161B;
  font-size: 0.84rem;
  font-weight: 600;
  white-space: nowrap;
  cursor: pointer;
  transition: background 0.18s ease, border-color 0.18s ease;
}
.btn-near-me:hover {
  background: #FDEFC8;
  border-color: #F6B51E;
}
.btn-near-me:disabled {
  opacity: 0.65;
  cursor: wait;
}
.near-me-status {
  margin-top: 6px;
  font-size: 0.8rem;
  color: var(--muted);
}
.near-me-status[hidden] { display: none; }
.filter-24h-btn {
  border: 1px solid rgba(20, 22, 27, 0.14);
  background: #FFFFFF;
  color: #14161B;
  padding: 9px 15px;
  border-radius: 10px;
  font-weight: 600;
  font-size: 0.88rem;
  cursor: pointer;
  transition: background 0.18s ease, border-color 0.18s ease;
}
.filter-24h-btn.active {
  background: #14161B;
  color: #F6B51E;
  font-weight: 700;
  border-color: #14161B;
}
.empty-filter-msg {
  background: #FFFFFF;
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 16px;
  padding: 18px;
  color: var(--muted);
  font-size: 0.92rem;
}
.empty-filter-msg[hidden] { display: none; }
.info-section {
  margin-top: 30px;
}
.info-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  margin-top: 12px;
}
@media (max-width: 860px) {
  .info-grid { grid-template-columns: 1fr; }
}
.info-card {
  background: #FFFFFF;
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 16px;
  padding: 18px;
  box-shadow: 0 10px 28px -16px rgba(60, 45, 20, 0.25);
}
.info-card h3 {
  font-size: 0.98rem;
  margin: 0 0 8px;
  color: #14161B;
}
.info-card p {
  margin: 0;
  font-size: 0.9rem;
  color: var(--muted);
}
.info-highlight {
  font-size: 1.32rem;
  font-weight: 800;
  color: #14161B;
  margin: 4px 0 6px;
}
.faq-grid {
  display: grid;
  gap: 10px;
  margin-top: 14px;
}
.faq-card {
  background: #FFFFFF;
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 16px;
  padding: 16px 18px;
  box-shadow: 0 10px 28px -16px rgba(60, 45, 20, 0.25);
}
.faq-card h3 {
  font-size: 0.98rem;
  margin: 0 0 6px;
  color: #14161B;
}
.faq-card p {
  margin: 0;
  font-size: 0.9rem;
  color: var(--muted);
}
.legal-card {
  background: #FFFFFF;
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 10px 28px -16px rgba(60, 45, 20, 0.25);
}
.legal-card h1 {
  margin-top: 0;
  font-size: clamp(1.65rem, 3vw, 2.2rem);
}
.legal-card h2 {
  font-size: 1.15rem;
  margin-top: 22px;
  margin-bottom: 8px;
}
.legal-card p, .legal-card li {
  color: #374151;
  font-size: 0.95rem;
}
.contact-form {
  display: grid;
  gap: 12px;
  margin-top: 18px;
  max-width: 620px;
}
.contact-form textarea {
  width: 100%;
  padding: 10px 12px;
  border-radius: 10px;
  border: 1.5px solid rgba(20, 22, 27, 0.18);
  background: #FFFFFF;
  color: #14161B;
  font-family: inherit;
  font-size: 0.95rem;
  min-height: 110px;
  resize: vertical;
}
.contact-form textarea:focus {
  outline: none;
  border-color: #F6B51E;
}
.contact-check {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  font-size: 0.86rem;
  color: var(--muted);
}
.contact-check input {
  width: auto;
  margin-top: 3px;
}
.contact-feedback {
  padding: 12px 14px;
  border-radius: 12px;
  background: #DCFCE7;
  color: #166534;
  font-size: 0.9rem;
  font-weight: 600;
}
.contact-feedback[hidden] { display: none; }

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
  padding: 12px 14px;
  background: #FFFFFF;
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 16px;
  color: #14161B;
  font-size: 0.9rem;
  box-shadow: 0 10px 28px -16px rgba(60, 45, 20, 0.25);
}
.muni-link:hover { border-color: #F6B51E; text-decoration: none; }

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
  background: #EFE8DC;
  border-top: 1px solid rgba(20, 22, 27, 0.08);
  padding: 26px 0 38px;
  color: #6B6F77;
  font-size: 0.84rem;
  text-align: center;
}
footer a { color: #14161B; font-weight: 600; }
.gh-footer-links {
  display: flex;
  gap: 16px;
  justify-content: center;
  flex-wrap: wrap;
  margin-top: 10px;
  font-size: 0.85rem;
}
.gh-cookie-banner {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: #14161B;
  border-top: 1px solid rgba(246, 181, 30, 0.35);
  color: #F4F0E8;
  padding: 14px 18px;
  z-index: 9999;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  font-size: 0.86rem;
  box-shadow: 0 -6px 24px rgba(0, 0, 0, 0.45);
}
.gh-cookie-banner a { color: #F6B51E; text-decoration: underline; }
.gh-cookie-banner[hidden] { display: none !important; }
@media (max-width: 768px) {
  .gh-cookie-banner { flex-direction: column; align-items: stretch; }
}

/* === GoRide Hero, Floating Pill Navbar, Tilted SVG Map & iPhone Lens === */
.gr-hero-wrap {
  position: relative;
  overflow: hidden;
  min-height: 680px;
  background: #F4F0E8;
  color: #14161B;
  padding: 24px 24px 56px;
  border-bottom: 1px solid #E5DFD3;
}
.gr-map-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  z-index: 0;
  overflow: hidden;
  cursor: crosshair;
}
.gr-map-svg {
  position: absolute;
  inset: -16%;
  width: 132%;
  height: 132%;
  transform: rotate(-12deg);
  transform-origin: center;
  display: block;
}
#grCarsLayer, #grRouteLine, #grFlagGroup { pointer-events: none; }
.gr-map-tooltip {
  position: fixed;
  z-index: 60;
  pointer-events: none;
  background: #14161B;
  color: #fff;
  font-size: 0.78rem;
  font-weight: 600;
  padding: 6px 12px;
  border-radius: 999px;
  box-shadow: 0 8px 20px rgba(20, 22, 27, 0.22);
  transform: translate(12px, -32px);
  white-space: nowrap;
}
.gr-map-tooltip[hidden] { display: none; }

.gr-nav-shell {
  position: relative;
  z-index: 50;
  max-width: 1200px;
  margin: 0 auto 32px;
}
.gr-nav-pill {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  background: rgba(248, 245, 238, 0.88);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 16px;
  padding: 12px 20px;
  box-shadow: 0 10px 30px rgba(20, 22, 27, 0.06);
}
.gr-logo {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  font-family: 'Inter Tight', 'Space Grotesk', sans-serif;
  font-weight: 800;
  font-size: 1.08rem;
  color: #14161B;
  text-decoration: none;
}
.gr-logo:hover { text-decoration: none; }
.gr-logo-badge {
  width: 32px;
  height: 32px;
  border-radius: 10px;
  background: #F6B51E;
  color: #14161B;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-weight: 900;
  font-size: 0.98rem;
}
.gr-nav-links {
  display: flex;
  align-items: center;
  gap: 20px;
  font-size: 0.9rem;
  font-weight: 600;
}
.gr-nav-links a {
  color: #6B6F77;
  display: inline-flex;
  align-items: center;
  gap: 6px;
}
.gr-nav-links a.active,
.gr-nav-links a:hover { color: #14161B; text-decoration: none; }
.gr-nav-dot { width: 6px; height: 6px; border-radius: 50%; background: #F6B51E; display: inline-block; }
.gr-nav-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: #14161B;
  color: #fff;
  padding: 10px 16px;
  border-radius: 12px;
  font-size: 0.86rem;
  font-weight: 700;
  transition: background 0.2s ease, color 0.2s ease;
}
.gr-nav-btn .gr-arrow { color: #F6B51E; transition: color 0.2s ease, transform 0.2s ease; }
.gr-nav-btn:hover { background: #F6B51E; color: #14161B; text-decoration: none; }
.gr-nav-btn:hover .gr-arrow { color: #14161B; transform: translateX(2px); }
@media (max-width: 768px) {
  .gr-nav-links { display: none; }
}

.gr-grid {
  position: relative;
  z-index: 2;
  max-width: 1200px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 40px;
  align-items: center;
}
@media (max-width: 900px) {
  .gr-grid { grid-template-columns: 1fr; gap: 28px; }
}
.gr-live-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: #FFFFFF;
  border: 1px solid rgba(20, 22, 27, 0.08);
  border-radius: 999px;
  padding: 6px 14px;
  font-size: 0.8rem;
  font-weight: 700;
  color: #14161B;
  box-shadow: 0 4px 14px rgba(20, 22, 27, 0.05);
  margin-bottom: 18px;
}
.gr-live-tag {
  background: #FDEFC8;
  color: #9A6700;
  padding: 2px 8px;
  border-radius: 999px;
  font-size: 0.72rem;
  letter-spacing: 0.04em;
}
.gr-pulse-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #F6B51E;
  animation: grPulse 1.6s infinite;
}
@keyframes grPulse {
  0%, 100% { box-shadow: 0 0 0 0 rgba(246, 181, 30, 0.65); }
  50% { box-shadow: 0 0 0 6px rgba(246, 181, 30, 0); }
}
.gr-h1 {
  font-family: 'Inter Tight', 'Inter', sans-serif;
  font-weight: 800;
  font-size: clamp(2.4rem, 4.5vw, 4.2rem);
  line-height: 1.04;
  letter-spacing: -0.03em;
  color: #14161B;
  margin: 0 0 16px;
}
.gr-h1-accent {
  display: block;
  color: #F6B51E;
  transition: opacity 0.25s ease, transform 0.25s ease;
}
.gr-h1-accent.is-fading { opacity: 0; transform: translateY(6px); }
.gr-sub {
  color: #6B6F77;
  font-size: 1.05rem;
  line-height: 1.55;
  max-width: 52ch;
  margin: 0 0 24px;
}
.gr-actions { display: flex; flex-wrap: wrap; gap: 12px; }
.gr-btn-primary {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  background: #14161B;
  color: #fff;
  padding: 14px 22px;
  border-radius: 14px;
  font-weight: 700;
  font-size: 0.95rem;
  border: none;
  cursor: pointer;
  box-shadow: 0 10px 24px rgba(20, 22, 27, 0.16);
  transition: transform 0.18s ease, background 0.2s ease, color 0.2s ease;
}
.gr-btn-primary span { color: #F6B51E; }
.gr-btn-primary:hover { background: #F6B51E; color: #14161B; transform: translateY(-1px); text-decoration: none; }
.gr-btn-primary:hover span { color: #14161B; }
.gr-btn-secondary {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: #FFFFFF;
  color: #14161B;
  border: 1px solid rgba(20, 22, 27, 0.14);
  padding: 14px 20px;
  border-radius: 14px;
  font-weight: 700;
  font-size: 0.95rem;
}
.gr-btn-secondary:hover { background: #F8F5EE; text-decoration: none; }

.gr-phone {
  width: 310px;
  max-width: 100%;
  margin: 0 auto;
  background: #14161B;
  border-radius: 42px;
  padding: 10px;
  box-shadow: 0 30px 60px rgba(20, 22, 27, 0.28), 0 0 0 1px rgba(255, 255, 255, 0.12) inset;
}
.gr-iphone-screen {
  background: #ECE6DA;
  border-radius: 34px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 540px;
  position: relative;
}
.gr-status-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 18px 6px;
  font-size: 0.74rem;
  font-weight: 700;
  color: #14161B;
  position: relative;
  z-index: 4;
}
.gr-island { width: 82px; height: 22px; background: #14161B; border-radius: 999px; }
.gr-lens-window { position: relative; flex: 1; min-height: 280px; overflow: hidden; background: #ECE6DA; }
.gr-lens-svg { width: 145%; height: 145%; transform: translate(-12%, -12%) rotate(-8deg); display: block; }
.gr-lens-pin {
  position: absolute;
  left: 50%;
  top: 48%;
  transform: translate(-50%, -50%);
  background: #F6B51E;
  color: #14161B;
  font-weight: 800;
  font-size: 0.75rem;
  padding: 6px 11px;
  border-radius: 999px;
  box-shadow: 0 8px 18px rgba(20, 22, 27, 0.22);
  border: 2px solid #fff;
  white-space: nowrap;
}
.gr-lens-chip {
  position: absolute;
  background: #FFFFFF;
  color: #14161B;
  font-size: 0.68rem;
  font-weight: 700;
  padding: 5px 9px;
  border-radius: 999px;
  box-shadow: 0 4px 12px rgba(20, 22, 27, 0.14);
  border: 1px solid rgba(20, 22, 27, 0.08);
  cursor: pointer;
}
.gr-lens-chip.active { background: #14161B; color: #F6B51E; }
.gr-sheet {
  background: #FFFFFF;
  border-radius: 22px 22px 0 0;
  padding: 16px;
  position: relative;
  z-index: 5;
  box-shadow: 0 -8px 24px rgba(20, 22, 27, 0.08);
}
.gr-fuel-cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
  margin-bottom: 12px;
}
.gr-fuel-card {
  background: #F8F5EE;
  border: 1.5px solid #E6E0D4;
  border-radius: 12px;
  padding: 8px 4px;
  text-align: center;
  cursor: pointer;
  color: #14161B;
  transition: border-color 0.18s ease, background 0.18s ease;
}
.gr-fuel-card.active { background: #FDEFC8; border-color: #F6B51E; }
.gr-fuel-card .fn { font-size: 0.7rem; font-weight: 700; color: #6B6F77; }
.gr-fuel-card .fp { font-size: 0.84rem; font-weight: 800; margin-top: 2px; }
.gr-hold-btn {
  position: relative;
  width: 100%;
  height: 46px;
  border-radius: 12px;
  border: none;
  background: #14161B;
  color: #FFFFFF;
  font-weight: 600;
  font-size: 0.88rem;
  overflow: hidden;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}
.gr-hold-fill {
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 0%;
  background: #F6B51E;
  transition: width 0.08s linear;
}
.gr-hold-label { position: relative; z-index: 2; display: inline-flex; align-items: center; gap: 8px; }
.gr-hold-btn.filled .gr-hold-label { color: #14161B; }
"""

JS_GASOLINA = """(function () {
  var fuelKey = 'g95';
  var litros = 50;
  var only24h = false;

  var fuelBtns = document.querySelectorAll('.fuel-btn');
  var filter24Btn = document.getElementById('filter-24h');
  var litrosInput = document.getElementById('calc-litros');
  var searchInput = document.getElementById('search-muni');
  var searchBox = document.getElementById('search-results-box');
  var nearMeBtn = document.getElementById('btn-near-me');
  var nearMeStatus = document.getElementById('near-me-status');

  var isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) ||
    (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  if (isIOS) {
    var mapLinks = document.querySelectorAll('a.btn-maps[data-apple-href]');
    for (var mIdx = 0; mIdx < mapLinks.length; mIdx++) {
      var appleHref = mapLinks[mIdx].getAttribute('data-apple-href');
      if (appleHref) mapLinks[mIdx].setAttribute('href', appleHref);
    }
    document.addEventListener('click', function (ev) {
      var link = ev.target && ev.target.closest ? ev.target.closest('a.btn-maps[data-apple-href]') : null;
      if (link) {
        var ah = link.getAttribute('data-apple-href');
        if (ah) link.setAttribute('href', ah);
      }
    });
  }

  function fmt(v) {
    return Number(v).toFixed(3).replace('.', ',');
  }
  function fmtEur(v) {
    return Number(v).toFixed(2).replace('.', ',') + ' €';
  }

  function actualizarResumenLocal() {
    var block = document.getElementById('local-summary-block');
    if (!block) return;
    var statsRaw = block.getAttribute('data-stats');
    if (!statsRaw) return;
    try {
      var stats = JSON.parse(statsRaw);
      var f = stats[fuelKey] || stats.g95;
      if (!f) return;
      var litrosEls = document.querySelectorAll('.js-litros-txt');
      for (var i = 0; i < litrosEls.length; i++) litrosEls[i].textContent = String(litros);

      var compVal = document.getElementById('local-comp-val');
      var compDet = document.getElementById('local-comp-detail');
      if (compVal && f.avg > 0 && f.nac > 0) {
        var diffAvg = f.avg - f.nac;
        var pct = (diffAvg / f.nac) * 100;
        var sign = diffAvg > 0 ? '+' : '';
        compVal.textContent = sign + fmt(diffAvg) + ' €/L';
        compVal.style.color = diffAvg <= 0 ? 'var(--cheap)' : 'var(--high)';
        if (compDet) {
          var relTxt = diffAvg <= 0 ? 'más barata' : 'más cara';
          compDet.textContent = 'Media local (' + fmt(f.avg) + ' €/L) frente a la media nacional (' + fmt(f.nac) + ' €/L): un ' + Math.abs(pct).toFixed(1).replace('.', ',') + '% ' + relTxt + '.';
        }
      }

      var saveVal = document.getElementById('local-save-val');
      var saveDet = document.getElementById('local-save-detail');
      if (saveVal && f.min > 0 && f.nac > 0) {
        var saveNac = (f.nac - f.min) * litros;
        var saveSpread = (f.max - f.min) * litros;
        if (saveNac >= 0) {
          saveVal.textContent = fmtEur(saveNac);
          saveVal.style.color = 'var(--cheap)';
          if (saveDet) {
            saveDet.textContent = 'En la estación más económica (' + fmt(f.min) + ' €/L) ahorras ' + fmtEur(saveNac) + ' vs la media nacional y hasta ' + fmtEur(saveSpread) + ' frente a la más cara local (' + fmt(f.max) + ' €/L).';
          }
        } else {
          saveVal.textContent = '+' + fmtEur(Math.abs(saveNac));
          saveVal.style.color = 'var(--mid)';
          if (saveDet) {
            saveDet.textContent = 'La más barata (' + fmt(f.min) + ' €/L) está ' + fmtEur(Math.abs(saveNac)) + ' sobre la media nacional, pero ahorras ' + fmtEur(saveSpread) + ' frente a la más cara local (' + fmt(f.max) + ' €/L).';
          }
        }
      }
    } catch (e) {}
  }

  function actualizarTarjetas() {
    var cards = document.querySelectorAll('.station-card');
    if (!cards.length) return;
    var container = cards[0].parentElement;
    var arr = Array.prototype.slice.call(cards);

    var mediaEl = document.getElementById('media-ref');
    var mediaRef = mediaEl ? parseFloat(mediaEl.dataset[fuelKey] || '0') : 0;
    var visibleCount = 0;

    arr.forEach(function (card) {
      var p = parseFloat(card.dataset[fuelKey] || '0');
      var is24 = card.dataset['24h'] === '1';
      var priceEl = card.querySelector('.price-val');
      var diffEl = card.querySelector('.diff-badge');
      if (p > 0 && (!only24h || is24)) {
        card.style.display = '';
        visibleCount++;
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

    var emptyMsg = document.getElementById('no-24h-msg');
    if (emptyMsg) {
      emptyMsg.hidden = visibleCount > 0;
    }

    var mediaValEl = document.getElementById('kpi-media-val');
    if (mediaValEl && mediaRef > 0) mediaValEl.textContent = fmt(mediaRef) + ' €/L';

    actualizarResumenLocal();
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

  if (filter24Btn) {
    filter24Btn.addEventListener('click', function () {
      only24h = !only24h;
      filter24Btn.classList.toggle('active', only24h);
      filter24Btn.setAttribute('aria-pressed', only24h ? 'true' : 'false');
      actualizarTarjetas();
    });
  }

  if (litrosInput) {
    litrosInput.addEventListener('input', function () {
      var v = parseFloat(litrosInput.value || '50');
      litros = isNaN(v) ? 50 : Math.max(1, Math.min(200, v));
      actualizarTarjetas();
    });
  }

  var indiceMunis = null;
  var indiceProvs = null;

  function haversineKm(lat1, lon1, lat2, lon2) {
    var R = 6371;
    var dLat = (lat2 - lat1) * Math.PI / 180;
    var dLon = (lon2 - lon1) * Math.PI / 180;
    var a = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
      Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  }

  function loadIndices() {
    var p1 = indiceMunis ? Promise.resolve(indiceMunis) : fetch('data/indice_municipios.json')
      .then(function (r) { return r.json(); })
      .then(function (data) { indiceMunis = data; return data; });
    var p2 = indiceProvs ? Promise.resolve(indiceProvs) : fetch('data/indice_provincias.json')
      .then(function (r) { return r.json(); })
      .then(function (data) { indiceProvs = data; return data; })
      .catch(function () { return []; });
    return Promise.all([p1, p2]);
  }

  if (searchInput && searchBox) {
    loadIndices()
      .then(function () { renderSearch(); })
      .catch(function () {});

    function renderSearch() {
      if (!indiceMunis) return;
      var q = (searchInput.value || '').toLowerCase().trim();
      var matches = [];
      for (var i = 0; i < indiceMunis.length; i++) {
        var m = indiceMunis[i];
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

  if (nearMeBtn) {
    nearMeBtn.addEventListener('click', function () {
      if (!navigator.geolocation) {
        if (nearMeStatus) {
          nearMeStatus.hidden = false;
          nearMeStatus.textContent = 'Tu navegador no permite geolocalización. Busca tu municipio o provincia arriba.';
        }
        return;
      }
      nearMeBtn.disabled = true;
      if (nearMeStatus) {
        nearMeStatus.hidden = false;
        nearMeStatus.textContent = 'Detectando tu ubicación para encontrar las gasolineras más baratas...';
      }
      navigator.geolocation.getCurrentPosition(
        function (pos) {
          var uLat = pos.coords.latitude;
          var uLon = pos.coords.longitude;
          loadIndices().then(function (res) {
            var munis = res[0] || [];
            var provs = res[1] || [];
            var bestM = null;
            var bestMDist = Infinity;
            for (var i = 0; i < munis.length; i++) {
              var m = munis[i];
              if (typeof m.lat === 'number' && typeof m.lon === 'number') {
                var d = haversineKm(uLat, uLon, m.lat, m.lon);
                if (d < bestMDist) { bestMDist = d; bestM = m; }
              }
            }
            var bestP = null;
            var bestPDist = Infinity;
            for (var j = 0; j < provs.length; j++) {
              var p = provs[j];
              if (typeof p.lat === 'number' && typeof p.lon === 'number') {
                var dp = haversineKm(uLat, uLon, p.lat, p.lon);
                if (dp < bestPDist) { bestPDist = dp; bestP = p; }
              }
            }
            if (bestM && bestMDist <= 25) {
              if (nearMeStatus) nearMeStatus.textContent = 'Localidad detectada: ' + bestM.n + ' (' + bestM.p + '). Abriendo ranking...';
              window.location.href = 'municipio/' + bestM.s + '.html';
            } else if (bestP) {
              if (nearMeStatus) nearMeStatus.textContent = 'Provincia detectada: ' + bestP.n + '. Abriendo ranking provincial...';
              window.location.href = 'provincia/' + bestP.s + '.html';
            } else if (bestM) {
              window.location.href = 'municipio/' + bestM.s + '.html';
            } else {
              nearMeBtn.disabled = false;
              if (nearMeStatus) nearMeStatus.textContent = 'No se pudo localizar un municipio cercano. Usa el buscador manual.';
            }
          }).catch(function () {
            nearMeBtn.disabled = false;
            if (nearMeStatus) nearMeStatus.textContent = 'Error cargando el índice de municipios. Inténtalo de nuevo.';
          });
        },
        function (err) {
          nearMeBtn.disabled = false;
          if (nearMeStatus) {
            nearMeStatus.hidden = false;
            nearMeStatus.textContent = err && err.code === 1
              ? 'Permiso de ubicación denegado. Puedes buscar tu municipio o código postal manualmente.'
              : 'No pudimos obtener tu ubicación en este momento. Usa el buscador manual.';
          }
        },
        { enableHighAccuracy: false, timeout: 10000, maximumAge: 300000 }
      );
    });
  }

  var contactForm = document.getElementById('ghContactForm');
  if (contactForm) {
    contactForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var nombre = (document.getElementById('c-nombre').value || '').trim();
      var email = (document.getElementById('c-email').value || '').trim();
      var asunto = (document.getElementById('c-asunto').value || 'Consulta GasolineraHoy').trim();
      var mensaje = (document.getElementById('c-mensaje').value || '').trim();
      var fb = document.getElementById('c-feedback');
      var body = 'Nombre: ' + nombre + '\\nCorreo: ' + email + '\\n\\n' + mensaje;
      var mailto = 'mailto:contacto@gasolinashoy.com?subject=' + encodeURIComponent('[GasolineraHoy] ' + asunto) + '&body=' + encodeURIComponent(body);
      window.location.href = mailto;
      if (fb) {
        fb.hidden = false;
        fb.textContent = 'Se ha abierto tu cliente de correo para enviar la consulta a contacto@gasolinashoy.com. Si no se abrió, escríbenos directamente a esa dirección.';
      }
      contactForm.reset();
    });
  }

  actualizarTarjetas();
})();

(function () {
  var phrases = ['en tu ruta.', 'hoy mismo.', 'sin dar rodeos.', 'al mejor precio.'];
  var rotEl = document.getElementById('grRotate');
  if (rotEl) {
    var pIdx = 0;
    setInterval(function () {
      rotEl.classList.add('is-fading');
      setTimeout(function () {
        pIdx = (pIdx + 1) % phrases.length;
        rotEl.textContent = phrases[pIdx];
        rotEl.classList.remove('is-fading');
      }, 250);
    }, 2600);
  }

  var cntEl = document.getElementById('grStationCount');
  if (cntEl && cntEl.dataset.target) {
    var target = parseInt(cntEl.dataset.target, 10) || 11376;
    var cur = Math.max(0, target - 420);
    var step = Math.ceil((target - cur) / 22);
    var tmr = setInterval(function () {
      cur = Math.min(target, cur + step);
      cntEl.textContent = cur.toLocaleString('es-ES');
      if (cur >= target) clearInterval(tmr);
    }, 28);
  }

  var carsLayer = document.getElementById('grCarsLayer');
  if (carsLayer) {
    var paths = [
      [{ x: 80, y: 160 }, { x: 420, y: 160 }, { x: 420, y: 420 }, { x: 80, y: 420 }],
      [{ x: 240, y: 80 }, { x: 760, y: 80 }, { x: 760, y: 310 }, { x: 240, y: 310 }],
      [{ x: 580, y: 120 }, { x: 1080, y: 120 }, { x: 1080, y: 520 }, { x: 580, y: 520 }],
      [{ x: 140, y: 280 }, { x: 920, y: 280 }, { x: 920, y: 560 }, { x: 140, y: 560 }]
    ];
    var colors = ['#14161B', '#F6B51E', '#334155', '#FFFFFF', '#0F766E', '#14161B'];
    var cars = [];
    for (var i = 0; i < 12; i++) {
      var rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
      rect.setAttribute('width', '14');
      rect.setAttribute('height', '8');
      rect.setAttribute('rx', '3');
      rect.setAttribute('fill', colors[i % colors.length]);
      rect.setAttribute('stroke', '#14161B');
      rect.setAttribute('stroke-width', '0.8');
      carsLayer.appendChild(rect);
      cars.push({ el: rect, path: paths[i % paths.length], seg: i % 4, t: (i * 0.23) % 1, speed: 0.0022 + (i % 3) * 0.0008 });
    }
    function tickCars() {
      for (var j = 0; j < cars.length; j++) {
        var c = cars[j];
        c.t += c.speed;
        if (c.t >= 1) { c.t -= 1; c.seg = (c.seg + 1) % c.path.length; }
        var a = c.path[c.seg];
        var b = c.path[(c.seg + 1) % c.path.length];
        var x = a.x + (b.x - a.x) * c.t;
        var y = a.y + (b.y - a.y) * c.t;
        var ang = Math.atan2(b.y - a.y, b.x - a.x) * (180 / Math.PI);
        c.el.setAttribute('transform', 'translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ') rotate(' + ang.toFixed(0) + ')');
      }
      requestAnimationFrame(tickCars);
    }
    requestAnimationFrame(tickCars);
  }

  var mapBg = document.getElementById('grMapBg');
  var tooltip = document.getElementById('grMapTooltip');
  var routeLine = document.getElementById('grRouteLine');
  var flagGroup = document.getElementById('grFlagGroup');
  var flagText = document.getElementById('grFlagText');
  var streets = ['Gran Vía', 'Paseo de la Castellana', 'Av. Diagonal', 'M-30 Sur', 'Av. Constitución'];
  if (mapBg && tooltip) {
    mapBg.addEventListener('mousemove', function (e) {
      tooltip.hidden = false;
      tooltip.style.left = e.clientX + 'px';
      tooltip.style.top = e.clientY + 'px';
      tooltip.textContent = 'Ir a gasolinera en ' + streets[Math.floor((e.clientX + e.clientY) / 170) % streets.length];
    });
    mapBg.addEventListener('mouseleave', function () { tooltip.hidden = true; });
    mapBg.addEventListener('click', function (e) {
      if (!routeLine || !flagGroup || !flagText) return;
      var svg = mapBg.querySelector('svg');
      if (!svg) return;
      var rect = svg.getBoundingClientRect();
      var x = ((e.clientX - rect.left) / rect.width) * 1200;
      var y = ((e.clientY - rect.top) / rect.height) * 700;
      routeLine.setAttribute('x1', '600'); routeLine.setAttribute('y1', '350');
      routeLine.setAttribute('x2', x.toFixed(0)); routeLine.setAttribute('y2', y.toFixed(0));
      routeLine.setAttribute('opacity', '1');
      flagGroup.setAttribute('transform', 'translate(' + x.toFixed(0) + ',' + y.toFixed(0) + ')');
      flagGroup.setAttribute('opacity', '1');
      var activeFuel = document.querySelector('.gr-fuel-card.active');
      var priceStr = activeFuel ? activeFuel.querySelector('.fp').textContent : '1,336 €/L';
      var mins = 2 + (Math.round(Math.abs(x - 600) + Math.abs(y - 350)) % 5);
      flagText.textContent = priceStr + ' · ' + mins + ' min';
    });
  }

  var fuelCards = document.querySelectorAll('.gr-fuel-card');
  var lensPin = document.getElementById('grLensPin');
  var lensChips = document.querySelectorAll('.gr-lens-chip');
  fuelCards.forEach(function (card) {
    card.addEventListener('click', function () {
      fuelCards.forEach(function (c) { c.classList.remove('active'); });
      card.classList.add('active');
      var targetBtn = document.querySelector('.fuel-tabs .fuel-btn[data-fuel="' + card.dataset.fuel + '"]');
      if (targetBtn) targetBtn.click();
      if (lensPin) lensPin.textContent = 'Mejor ' + card.querySelector('.fn').textContent + ' · ' + card.querySelector('.fp').textContent;
    });
  });
  lensChips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      lensChips.forEach(function (c) { c.classList.remove('active'); });
      chip.classList.add('active');
      if (lensPin) lensPin.textContent = chip.dataset.brand + ' · ' + chip.dataset.price + ' €/L';
    });
  });

  var holdBtn = document.getElementById('grHoldBtn');
  var holdFill = document.getElementById('grHoldFill');
  if (holdBtn && holdFill) {
    var holdTimer = null;
    var pct = 0;
    function completeSearch() {
      clearInterval(holdTimer);
      holdFill.style.width = '100%';
      holdBtn.classList.add('filled');
      var input = document.getElementById('search-muni');
      if (input) {
        input.scrollIntoView({ behavior: 'smooth', block: 'center' });
        setTimeout(function () { input.focus(); pct = 0; holdFill.style.width = '0%'; holdBtn.classList.remove('filled'); }, 650);
      }
    }
    function startHold() {
      clearInterval(holdTimer);
      holdTimer = setInterval(function () {
        pct += 14;
        holdFill.style.width = Math.min(100, pct) + '%';
        if (pct >= 100) completeSearch();
      }, 45);
    }
    holdBtn.addEventListener('mousedown', startHold);
    holdBtn.addEventListener('touchstart', startHold, { passive: true });
    holdBtn.addEventListener('click', function () { if (pct < 100) completeSearch(); });
    window.addEventListener('mouseup', function () {
      if (pct > 0 && pct < 100) { clearInterval(holdTimer); pct = 0; holdFill.style.width = '0%'; }
    });
  }

  if (!localStorage.getItem('gh_cookie_consent')) {
    var cb = document.getElementById('ghCookieBanner');
    if (cb) cb.hidden = false;
  }
  window.setGhCookie = function (val) {
    localStorage.setItem('gh_cookie_consent', val);
    var cb = document.getElementById('ghCookieBanner');
    if (cb) cb.hidden = true;
    var st = document.getElementById('cookie-consent-status');
    if (st) st.textContent = val === 'accepted' ? 'Cookies publicitarias y analíticas aceptadas.' : 'Solo cookies técnicas esenciales activas.';
  };
  window.openGhCookieBanner = function () {
    var cb = document.getElementById('ghCookieBanner');
    if (cb) cb.hidden = false;
  };
  var consentStatusEl = document.getElementById('cookie-consent-status');
  if (consentStatusEl) {
    var curConsent = localStorage.getItem('gh_cookie_consent');
    consentStatusEl.textContent = curConsent === 'accepted'
      ? 'Estado actual: cookies publicitarias y analíticas aceptadas.'
      : curConsent === 'rejected'
        ? 'Estado actual: solo cookies técnicas esenciales.'
        : 'Estado actual: pendiente de selección.';
  }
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


def fmt_eur(val: float) -> str:
    return f"{val:.2f}".replace(".", ",") + " €"


def es_24h(horario: str) -> bool:
    h = re.sub(r"\s+", " ", (horario or "").strip().upper())
    if not h:
        return False
    if h in {"L-D: 24H", "L-D: 00:00-23:59", "L-M: 24H; J-D: 24H", "L-V: 00:00-23:59; S-D: 24H"}:
        return True
    return bool(re.search(r"\bL-D:\s*24\s*H\b", h))


def dedupe_station_list(items: list[dict]) -> list[dict]:
    """Garantiza que no haya ningún IDEESS repetido dentro de una lista."""
    res = []
    seen = set()
    for st in items:
        sid = (st.get("id") or "").strip()
        key = sid if sid else (st.get("rotulo"), st.get("direccion"), st.get("slug_muni"))
        if key in seen:
            continue
        seen.add(key)
        res.append(st)
    return res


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
  <link rel="stylesheet" href="{prefix}assets/style.css?v={ASSET_VER}">
  {ld_scripts}
</head>"""


def topbar_html(prefix: str = "") -> str:
    return f"""<div class="gr-nav-shell" style="padding:14px 18px 0;">
  <header class="gr-nav-pill">
    <a class="gr-logo" href="{prefix}index.html">
      <span class="gr-logo-badge">G</span>
      <span>GasolineraHoy</span>
    </a>
    <nav class="gr-nav-links" aria-label="Navegación principal">
      <a class="active" href="{prefix}index.html#buscador"><span class="gr-nav-dot"></span> Buscador</a>
      <a href="{prefix}index.html#ranking">Ranking nacional</a>
      <a href="{prefix}index.html#provincias">50 Provincias</a>
    </nav>
    <a class="gr-nav-btn" href="{prefix}index.html#buscador">Comparar ahora <span class="gr-arrow">→</span></a>
  </header>
</div>"""


def footer_html(fecha_api: str, prefix: str = "") -> str:
    return f"""<footer><div class="wrap">GasolineraHoy España · Fuente oficial: Ministerio para la Transición Ecológica y el Reto Demográfico (MITERD, {html.escape(fecha_api)}).<div class="gh-footer-links"><a href="{prefix}sobre-nosotros.html">Sobre nosotros</a><a href="{prefix}contacto.html">Contacto</a><a href="{prefix}aviso-legal.html">Aviso Legal</a><a href="{prefix}privacidad.html">Privacidad</a><a href="{prefix}cookies.html">Cookies</a></div></div></footer>"""


def cookie_banner_html(prefix: str = "") -> str:
    return f"""<div id="ghCookieBanner" class="gh-cookie-banner" hidden><span>Usamos almacenamiento local técnico y cookies publicitarias de terceros (Google AdSense) si las aceptas. <a href="{prefix}cookies.html">Política de Cookies</a></span><div style="display:flex;gap:8px;"><button type="button" class="fuel-btn active" onclick="setGhCookie('accepted')">Aceptar</button><button type="button" class="fuel-btn" onclick="setGhCookie('rejected')">Rechazar</button></div></div>"""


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

    lat = st["lat"].replace(",", ".").strip()
    lon = st["lon"].replace(",", ".").strip()
    addr_q = quote_plus(" ".join(x for x in [st["rotulo"], st["direccion"], st["cp"], st["municipio"], st["provincia"], "España"] if x))
    if lat and lon:
        gmaps_url = f"https://www.google.com/maps/dir/?api=1&destination={lat},{lon}"
        amaps_url = f"https://maps.apple.com/?daddr={lat},{lon}&dirflg=d"
    else:
        gmaps_url = f"https://www.google.com/maps/dir/?api=1&destination={addr_q}"
        amaps_url = f"https://maps.apple.com/?daddr={addr_q}&dirflg=d"

    flag_24h = "1" if st.get("is_24h") else "0"
    return f"""<article class="station-card" data-ideess="{html.escape(st['id'])}" data-24h="{flag_24h}" data-g95="{st['g95']:.3f}" data-gasoleo="{st['gasoleo']:.3f}" data-g98="{st['g98']:.3f}" data-glp="{st['glp']:.3f}">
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
    <a class="btn-maps" href="{gmaps_url}" data-apple-href="{amaps_url}" target="_blank" rel="noopener noreferrer">Cómo llegar (Maps)</a>
  </div>
</article>"""


def fuel_controls_html(medias: dict, show_search: bool = False, show_24h: bool = False) -> str:
    search_field = ""
    if show_search:
        search_field = """<div class="ctrl">
      <label for="search-muni">Buscar municipio o código postal</label>
      <div class="search-row">
        <input id="search-muni" type="search" placeholder="Ej: Madrid, Navalcarnero, 28600, Valencia...">
        <button type="button" id="btn-near-me" class="btn-near-me" title="Detectar localidad más cercana">📍 Cerca de mí</button>
      </div>
      <div id="near-me-status" class="near-me-status" aria-live="polite" hidden></div>
    </div>"""
    btn_24h = '<button type="button" id="filter-24h" class="filter-24h-btn" aria-pressed="false">🕒 Solo 24h</button>' if show_24h else ""
    return f"""<div id="media-ref" data-g95="{medias['g95']:.3f}" data-gasoleo="{medias['gasoleo']:.3f}" data-g98="{medias['g98']:.3f}" data-glp="{medias['glp']:.3f}"></div>
  <div class="fuel-tabs" role="tablist" aria-label="Seleccionar carburante">
    <button type="button" class="fuel-btn active" data-fuel="g95">Gasolina 95 E5</button>
    <button type="button" class="fuel-btn" data-fuel="gasoleo">Gasóleo A</button>
    <button type="button" class="fuel-btn" data-fuel="g98">Gasolina 98 E5</button>
    <button type="button" class="fuel-btn" data-fuel="glp">GLP (Autogás)</button>
    {btn_24h}
  </div>
  <div class="controls-panel" style="{'grid-template-columns: 2fr 1fr;' if show_search else 'grid-template-columns: 1fr; max-width:340px;'}">
    {search_field}
    <div class="ctrl">
      <label for="calc-litros">Tamaño de depósito (litros)</label>
      <input id="calc-litros" type="number" min="10" max="150" value="50">
    </div>
  </div>"""


def build_local_info_block(nombre: str, ests: list[dict], medias_loc: dict, medias_nac: dict, fecha_api: str, es_provincia: bool = False) -> tuple[str, list[dict]]:
    """Genera bloque informativo con comparativa nacional, ahorro por depósito, 24h y 3 FAQs locales."""
    stats = {}
    for k, _, _ in COMBUSTIBLES:
        vals = [x[k] for x in ests if x[k] > 0]
        stats[k] = {
            "min": round(min(vals), 3) if vals else 0.0,
            "max": round(max(vals), 3) if vals else 0.0,
            "avg": medias_loc.get(k, 0.0),
            "nac": medias_nac.get(k, 0.0),
        }

    ref_key = "g95" if stats["g95"]["min"] > 0 else "gasoleo"
    ref = stats[ref_key]
    ref_label = "Gasolina 95 E5" if ref_key == "g95" else "Gasóleo A"
    diff_avg = (ref["avg"] - ref["nac"]) if (ref["avg"] > 0 and ref["nac"] > 0) else 0.0
    pct_avg = (abs(diff_avg) / ref["nac"] * 100.0) if ref["nac"] > 0 else 0.0
    comp_sign = "+" if diff_avg > 0 else ""
    comp_color = "var(--cheap)" if diff_avg <= 0 else "var(--high)"
    comp_rel = "más barata" if diff_avg <= 0 else "más cara"

    save_nac_50 = ((ref["nac"] - ref["min"]) * 50.0) if (ref["min"] > 0 and ref["nac"] > 0) else 0.0
    save_spread_50 = ((ref["max"] - ref["min"]) * 50.0) if (ref["min"] > 0 and ref["max"] > 0) else 0.0
    save_color = "var(--cheap)" if save_nac_50 >= 0 else "var(--mid)"
    if save_nac_50 >= 0:
        save_val_txt = fmt_eur(save_nac_50)
        save_det_txt = (
            f"En la estación más económica ({fmt_p(ref['min'])} €/L) ahorras {fmt_eur(save_nac_50)} "
            f"vs la media nacional y hasta {fmt_eur(save_spread_50)} frente a la más cara local ({fmt_p(ref['max'])} €/L)."
        )
    else:
        save_val_txt = "+" + fmt_eur(abs(save_nac_50))
        save_det_txt = (
            f"La más barata ({fmt_p(ref['min'])} €/L) está {fmt_eur(abs(save_nac_50))} sobre la media nacional, "
            f"pero ahorras {fmt_eur(save_spread_50)} frente a la más cara local ({fmt_p(ref['max'])} €/L)."
        )

    ests_24h = [x for x in ests if x.get("is_24h")]
    count_24h = len(ests_24h)
    best_st = min(
        [x for x in ests if x[ref_key] > 0],
        key=lambda x: x[ref_key],
        default=(ests[0] if ests else None),
    )
    best_24h = min(
        [x for x in ests_24h if x[ref_key] > 0],
        key=lambda x: x[ref_key],
        default=(ests_24h[0] if ests_24h else None),
    )

    tipo_lugar = f"la provincia de {nombre}" if es_provincia else nombre
    q1 = f"¿Cuál es la gasolinera más barata en {nombre} hoy?"
    if best_st:
        p_best = best_st[ref_key] or best_st["g95"] or best_st["gasoleo"]
        a1 = (
            f"Según el boletín oficial del MITERD ({fecha_api}), la estación más barata de {tipo_lugar} es "
            f"{best_st['rotulo']}, ubicada en {best_st['direccion']} ({best_st['municipio']}), "
            f"con {ref_label} a {fmt_p(p_best)} €/L y horario {best_st['horario']}."
        )
    else:
        a1 = f"Consulta el listado superior para ver los precios actualizados en {tipo_lugar}."

    q2 = f"¿Cuánto se ahorra al llenar un depósito de 50 litros en {nombre} frente a la media nacional?"
    if ref["min"] > 0 and ref["nac"] > 0:
        if save_nac_50 >= 0:
            a2 = (
                f"Repostando {ref_label} en la estación más económica de {tipo_lugar} ({fmt_p(ref['min'])} €/L frente a "
                f"la media nacional de {fmt_p(ref['nac'])} €/L), ahorras {fmt_eur(save_nac_50)} en un depósito de 50 litros. "
                f"Entre la estación más barata y la más cara de la zona ({fmt_p(ref['max'])} €/L) la diferencia alcanza {fmt_eur(save_spread_50)}."
            )
        else:
            a2 = (
                f"La media nacional de {ref_label} es {fmt_p(ref['nac'])} €/L, mientras que la opción más económica en {tipo_lugar} "
                f"marca {fmt_p(ref['min'])} €/L. Aun así, comparar entre estaciones locales permite ahorrar {fmt_eur(save_spread_50)} "
                f"en un depósito de 50 litros frente a la más cara ({fmt_p(ref['max'])} €/L)."
            )
    else:
        a2 = f"Utiliza la calculadora superior indicando los litros de tu depósito para estimar el ahorro exacto en {tipo_lugar}."

    q3 = f"¿Cuántas gasolineras 24 horas hay en {nombre}?"
    if count_24h > 0 and best_24h:
        p24 = best_24h[ref_key] or best_24h["g95"] or best_24h["gasoleo"]
        a3 = (
            f"En {tipo_lugar} hay {count_24h} estaciones de servicio abiertas 24 horas de un total de {len(ests)} gasolineras activas. "
            f"La opción 24h más económica es {best_24h['rotulo']} ({best_24h['direccion']}) a {fmt_p(p24)} €/L en {ref_label}."
        )
    else:
        a3 = (
            f"Actualmente no figuran estaciones con apertura 24 horas continuada entre las {len(ests)} gasolineras registradas en {tipo_lugar} "
            f"en el registro oficial del MITERD, por lo que conviene revisar el horario de apertura indicado en cada tarjeta."
        )

    faq_entities = [
        {"@type": "Question", "name": q1, "acceptedAnswer": {"@type": "Answer", "text": a1}},
        {"@type": "Question", "name": q2, "acceptedAnswer": {"@type": "Answer", "text": a2}},
        {"@type": "Question", "name": q3, "acceptedAnswer": {"@type": "Answer", "text": a3}},
    ]

    stats_json = html.escape(json.dumps(stats, ensure_ascii=False))
    txt_24h_card = (
        f"De {len(ests)} estaciones registradas en {html.escape(nombre)}. Más barata 24h: {html.escape(best_24h['rotulo'])} ({fmt_p(best_24h[ref_key] or best_24h['g95'] or best_24h['gasoleo'])} €/L)."
        if count_24h > 0 and best_24h
        else f"De {len(ests)} estaciones registradas en {html.escape(nombre)}. Consulta el horario comercial en cada tarjeta."
    )

    block_html = f"""<section id="local-summary-block" class="info-section" data-stats="{stats_json}">
  <h2>Comparativa y ahorro en {html.escape(nombre)}</h2>
  <div class="info-grid">
    <div class="info-card">
      <h3>Frente a la media nacional</h3>
      <div class="info-highlight mono" id="local-comp-val" style="color:{comp_color};">{comp_sign}{fmt_p(diff_avg)} €/L</div>
      <p id="local-comp-detail">Media local ({fmt_p(ref['avg'])} €/L) frente a la media nacional ({fmt_p(ref['nac'])} €/L): un {f"{pct_avg:.1f}".replace(".", ",")}% {comp_rel}.</p>
    </div>
    <div class="info-card">
      <h3>Ahorro con depósito de <span class="js-litros-txt">50</span> L</h3>
      <div class="info-highlight mono" id="local-save-val" style="color:{save_color};">{save_val_txt}</div>
      <p id="local-save-detail">{html.escape(save_det_txt)}</p>
    </div>
    <div class="info-card">
      <h3>Estaciones abiertas 24 horas</h3>
      <div class="info-highlight mono">{count_24h} de {len(ests)}</div>
      <p>{txt_24h_card}</p>
    </div>
  </div>
  <h2 style="margin-top:26px;">Preguntas frecuentes en {html.escape(nombre)}</h2>
  <div class="faq-grid">
    <article class="faq-card"><h3>{html.escape(q1)}</h3><p>{html.escape(a1)}</p></article>
    <article class="faq-card"><h3>{html.escape(q2)}</h3><p>{html.escape(a2)}</p></article>
    <article class="faq-card"><h3>{html.escape(q3)}</h3><p>{html.escape(a3)}</p></article>
  </div>
</section>"""
    return block_html, faq_entities


def generar_sitio(datos: dict):
    lista_raw = datos.get("ListaEESSPrecio", [])
    fecha_api = datos.get("Fecha") or datetime.now().strftime("%d/%m/%Y %H:%M")

    estaciones_raw = []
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
        horario_raw = (row.get("Horario") or "Consultar").strip()
        estaciones_raw.append({
            "id": str(row.get("IDEESS") or "").strip(),
            "rotulo": (row.get("Rótulo") or "Estación de Servicio").strip(),
            "direccion": (row.get("Dirección") or "").strip().title(),
            "cp": (row.get("C.P.") or "").strip(),
            "horario": horario_raw,
            "is_24h": es_24h(horario_raw),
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

    # 1) Deduplicación estricta por identificador oficial único del Ministerio (IDEESS)
    dedup_id: dict[str, dict] = {}
    sin_id: list[dict] = []
    for st in estaciones_raw:
        st_min = st["g95"] or st["gasoleo"] or st["g98"] or st["glp"] or 99.0
        ideess = st["id"]
        if not ideess:
            sin_id.append(st)
            continue
        prev = dedup_id.get(ideess)
        if prev is None:
            dedup_id[ideess] = st
        else:
            prev_min = prev["g95"] or prev["gasoleo"] or prev["g98"] or prev["glp"] or 99.0
            if st_min < prev_min:
                dedup_id[ideess] = st

    # 2) Deduplicación secundaria por rótulo + dirección + municipio (márgenes duplicados sin distinción)
    dedup: dict[tuple[str, str, str], dict] = {}
    for st in list(dedup_id.values()) + sin_id:
        key = (slugify(st["rotulo"]), slugify(st["direccion"]), st["slug_muni"])
        st_min = st["g95"] or st["gasoleo"] or st["g98"] or st["glp"] or 99.0
        prev = dedup.get(key)
        if prev is None:
            dedup[key] = st
        else:
            prev_min = prev["g95"] or prev["gasoleo"] or prev["g98"] or prev["glp"] or 99.0
            if st_min < prev_min:
                dedup[key] = st
    estaciones = dedupe_station_list(list(dedup.values()))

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

    # Índice ligero de los 250 municipios (con centroide para "Cerca de mí")
    def calc_centroide(ests_list: list[dict]) -> tuple[float | None, float | None]:
        coords = []
        for x in ests_list:
            la = parse_float(x.get("lat", ""))
            lo = parse_float(x.get("lon", ""))
            if -90 <= la <= 90 and -180 <= lo <= 180 and (la != 0 or lo != 0):
                coords.append((la, lo))
        if not coords:
            return None, None
        return round(sum(c[0] for c in coords) / len(coords), 4), round(sum(c[1] for c in coords) / len(coords), 4)

    indice_muni = []
    for slug_m, info in top_municipios:
        ests = info["estaciones"]
        g95_min = min((x["g95"] for x in ests if x["g95"] > 0), default=0.0)
        die_min = min((x["gasoleo"] for x in ests if x["gasoleo"] > 0), default=0.0)
        g98_min = min((x["g98"] for x in ests if x["g98"] > 0), default=0.0)
        glp_min = min((x["glp"] for x in ests if x["glp"] > 0), default=0.0)
        m_lat, m_lon = calc_centroide(ests)
        entry_m = {
            "s": slug_m,
            "sp": info["slug_prov"],
            "n": info["nombre"],
            "p": info["provincia"],
            "cp": " ".join(sorted(info["cps"])[:5]),
            "g95": g95_min,
            "gasoleo": die_min,
            "g98": g98_min,
            "glp": glp_min,
        }
        if m_lat is not None and m_lon is not None:
            entry_m["lat"] = m_lat
            entry_m["lon"] = m_lon
        indice_muni.append(entry_m)
    with open(os.path.join(OUT_DIR, "data", "indice_municipios.json"), "w", encoding="utf-8") as f:
        json.dump(indice_muni, f, ensure_ascii=False)

    indice_prov = []
    for slug_p, p_info in top_provincias:
        p_lat, p_lon = calc_centroide(p_info["estaciones"])
        entry_p = {"s": slug_p, "n": p_info["nombre"]}
        if p_lat is not None and p_lon is not None:
            entry_p["lat"] = p_lat
            entry_p["lon"] = p_lon
        indice_prov.append(entry_p)
    with open(os.path.join(OUT_DIR, "data", "indice_provincias.json"), "w", encoding="utf-8") as f:
        json.dump(indice_prov, f, ensure_ascii=False)

    urls = [f"{BASE_URL}/"]

    # Páginas de 50 provincias
    for slug_p, p_info in top_provincias:
        ests = dedupe_station_list(p_info["estaciones"])
        medias_p = calcular_medias(ests)
        top_ests = dedupe_station_list(sorted(
            [x for x in ests if x["g95"] > 0 or x["gasoleo"] > 0],
            key=lambda x: x["g95"] or x["gasoleo"] or 99,
        ))[:25]
        cards_html = "".join(render_station_card(st, medias_p["g95"] or medias_nac["g95"]) for st in top_ests)
        local_block_html, faq_entities_p = build_local_info_block(
            p_info["nombre"], ests, medias_p, medias_nac, fecha_api, es_provincia=True
        )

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
        ld_faq_p = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": faq_entities_p,
        }
        html_p = f"""{head_html(titulo, desc, canon, prefix="../", json_ld_list=[ld_bc, ld_faq_p])}
<body>
{topbar_html(prefix="../")}
<main class="wrap">
  <nav class="breadcrumbs"><a href="../index.html">España</a> / <span>{html.escape(p_info['nombre'])}</span></nav>
  <section class="hero" style="padding-top:12px;">
    <h1>Gasolineras más baratas en {html.escape(p_info['nombre'])}</h1>
    <p class="lead">Precios oficiales del Ministerio actualizados ({html.escape(fecha_api)}). Compara estaciones y calcula tu ahorro por depósito.</p>
    {fuel_controls_html(medias_p, show_search=False, show_24h=False)}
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
  {local_block_html}
  {f'<section style="margin-top:32px;"><h2>Municipios en {html.escape(p_info["nombre"])}</h2><div class="search-results">{links_munis}</div></section>' if links_munis else ''}
</main>
{footer_html(fecha_api, prefix="../")}
{cookie_banner_html(prefix="../")}
<script src="../assets/app.js?v={ASSET_VER}"></script>
</body></html>"""
        with open(os.path.join(OUT_DIR, "provincia", f"{slug_p}.html"), "w", encoding="utf-8") as f:
            f.write(html_p)
        urls.append(canon)

    prov_dir = os.path.join(OUT_DIR, "provincia")
    for fname in os.listdir(prov_dir):
        if fname.endswith(".html") and fname[:-5] not in slugs_prov_validos:
            os.remove(os.path.join(prov_dir, fname))

    # Páginas de 250 municipios
    for slug_m, m_info in top_municipios:
        ests = dedupe_station_list(m_info["estaciones"])
        medias_m = calcular_medias(ests)
        prov_ests = por_prov[m_info["slug_prov"]]["estaciones"]
        medias_p = calcular_medias(prov_ests)
        top_ests = dedupe_station_list(sorted(
            [x for x in ests if x["g95"] > 0 or x["gasoleo"] > 0 or x["g98"] > 0 or x["glp"] > 0],
            key=lambda x: x["g95"] or x["gasoleo"] or x["g98"] or x["glp"] or 99,
        ))[:30]
        cards_html = "".join(render_station_card(st, medias_p["g95"] or medias_nac["g95"]) for st in top_ests)
        local_block_html, faq_entities_m = build_local_info_block(
            m_info["nombre"], ests, medias_m, medias_nac, fecha_api, es_provincia=False
        )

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
        desc = f"Encuentra la gasolina 95 y gasóleo A más baratos hoy en {m_info['nombre']}. Direcciones, horarios, comparativa provincial y ruta directa GPS."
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
            "mainEntity": faq_entities_m,
        }
        html_m = f"""{head_html(titulo, desc, canon, prefix="../", json_ld_list=[ld_bc, ld_faq])}
<body>
{topbar_html(prefix="../")}
<main class="wrap">
  <nav class="breadcrumbs"><a href="../index.html">España</a> / {prov_link} / <span>{html.escape(m_info['nombre'])}</span></nav>
  <section class="hero" style="padding-top:12px;">
    <h1>Gasolineras más baratas en {html.escape(m_info['nombre'])}</h1>
    <p class="lead">Comparativa en tiempo real frente a la media de {html.escape(m_info['provincia'])} ({html.escape(fecha_api)}).</p>
    {fuel_controls_html(medias_p, show_search=False, show_24h=True)}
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
    <div id="no-24h-msg" class="empty-filter-msg" hidden>No hay estaciones abiertas 24 horas con este carburante en {html.escape(m_info['nombre'])}. Pulsa de nuevo <strong>Solo 24h</strong> para ver todas las estaciones.</div>
  </section>
  {local_block_html}
  {f'<section style="margin-top:32px;"><h2>Municipios cercanos en {html.escape(m_info["provincia"])}</h2><div class="search-results">{links_cercanos}</div></section>' if links_cercanos else ''}
</main>
{footer_html(fecha_api, prefix="../")}
{cookie_banner_html(prefix="../")}
<script src="../assets/app.js?v={ASSET_VER}"></script>
</body></html>"""
        with open(os.path.join(OUT_DIR, "municipio", f"{slug_m}.html"), "w", encoding="utf-8") as f:
            f.write(html_m)
        urls.append(canon)

    muni_dir = os.path.join(OUT_DIR, "municipio")
    for fname in os.listdir(muni_dir):
        if fname.endswith(".html") and fname[:-5] not in slugs_muni_validos:
            os.remove(os.path.join(muni_dir, fname))

    # Portada nacional
    top_nacional = dedupe_station_list(sorted(
        [x for x in estaciones if x["g95"] > 0.8],
        key=lambda x: x["g95"],
    ))[:20]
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
{footer_html(fecha_api, prefix="")}
{cookie_banner_html(prefix="")}
<script src="assets/app.js?v={ASSET_VER}"></script>
</body></html>"""
    with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_home)

    # Páginas editoriales, legales y de contacto (cumplimiento completo Google AdSense)
    legal_pages = {
        "sobre-nosotros.html": (
            "Sobre nosotros",
            "Metodología, fuente oficial MITERD y transparencia editorial de GasolineraHoy España.",
            f"""<p><strong>GasolineraHoy España</strong> (<a href="{BASE_URL}/">gasolinashoy.com</a>) es una herramienta gratuita e independiente diseñada para ayudar a los conductores a localizar las estaciones de servicio más económicas de su municipio y provincia en segundos, reduciendo el gasto por depósito sin registros ni aplicaciones pesadas.</p>
<h2>Fuente oficial de datos (MITERD)</h2>
<p>Todos los precios publicados proceden directamente del servicio oficial de información de precios de carburantes en estaciones de servicio terrestres del <strong>Ministerio para la Transición Ecológica y el Reto Demográfico (MITERD)</strong>. La actualización del catálogo nacional se realiza de forma automatizada dos veces al día (07:30 y 15:30, hora peninsular española).</p>
<h2>Metodología y deduplicación</h2>
<p>Para garantizar la máxima precisión en los rankings y comparativas:</p>
<ul>
  <li><strong>Identificador único oficial (IDEESS):</strong> cada estación de servicio se identifica y deduplica estrictamente mediante su código oficial <code>IDEESS</code> asignado por el Ministerio, evitando duplicidades en listados municipales, provinciales y en el ranking nacional.</li>
  <li><strong>Cálculo de medias reales:</strong> calculamos las medias aritméticas nacionales, provinciales y municipales únicamente sobre estaciones con precio vigente comunicado para cada carburante (Gasolina 95 E5, Gasóleo A, Gasolina 98 E5 y GLP).</li>
  <li><strong>Cálculo de ahorro personalizado:</strong> la calculadora compara cada estación frente a la media de referencia aplicando la capacidad de depósito seleccionada por el usuario (por defecto, 50 litros).</li>
</ul>
<h2>Independencia y financiación</h2>
<p>El acceso a todas las funcionalidades del comparador es 100 % gratuito. El mantenimiento técnico del proyecto y la infraestructura se financian mediante espacios publicitarios no intrusivos (Google AdSense) y sin alterar nunca el orden objetivo de los precios oficiales.</p>
<p>¿Has detectado una incidencia en una estación o deseas contactar con el equipo editorial? Escríbenos a <a href="mailto:contacto@gasolinashoy.com">contacto@gasolinashoy.com</a> o visita nuestra <a href="contacto.html">página de contacto</a>.</p>"""
        ),
        "contacto.html": (
            "Contacto",
            "Contacta con GasolineraHoy España para incidencias de precios, estaciones o consultas editoriales.",
            """<p>Si deseas comunicarnos una incidencia en los horarios o precios de una estación de servicio, sugerir mejoras o realizar una consulta comercial o de privacidad, puedes escribirnos directamente a <a href="mailto:contacto@gasolinashoy.com"><strong>contacto@gasolinashoy.com</strong></a> o utilizar el siguiente formulario:</p>
<form id="ghContactForm" class="contact-form">
  <div class="ctrl">
    <label for="c-nombre">Nombre</label>
    <input id="c-nombre" type="text" required placeholder="Tu nombre">
  </div>
  <div class="ctrl">
    <label for="c-email">Correo electrónico</label>
    <input id="c-email" type="email" required placeholder="tu@correo.com">
  </div>
  <div class="ctrl">
    <label for="c-asunto">Asunto</label>
    <select id="c-asunto">
      <option value="Incidencia de precio u horario">Incidencia de precio u horario</option>
      <option value="Estación faltante o duplicada">Estación faltante o duplicada</option>
      <option value="Consulta editorial o publicitaria">Consulta editorial o publicitaria</option>
      <option value="Privacidad y protección de datos">Privacidad y protección de datos</option>
    </select>
  </div>
  <div class="ctrl">
    <label for="c-mensaje">Mensaje</label>
    <textarea id="c-mensaje" required placeholder="Describe tu consulta o indica el municipio y estación de servicio..."></textarea>
  </div>
  <label class="contact-check">
    <input type="checkbox" required>
    <span>He leído y acepto la <a href="privacidad.html">Política de Privacidad</a> para la gestión de esta consulta.</span>
  </label>
  <div>
    <button type="submit" class="btn-maps" style="margin-top:0;cursor:pointer;">Enviar mensaje</button>
  </div>
  <div id="c-feedback" class="contact-feedback" hidden></div>
</form>
<p style="margin-top:16px;font-size:0.86rem;color:var(--muted);">Nota: los precios oficiales de surtidor son remitidos diariamente por cada estación al Ministerio (MITERD); en caso de discrepancia puntual prevalece siempre el precio marcado en el monolito de la gasolinera.</p>"""
        ),
        "aviso-legal.html": (
            "Aviso Legal",
            "Aviso Legal y condiciones de uso de GasolineraHoy España.",
            f"""<p>En cumplimiento de la Ley 34/2002, de 11 de julio, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa que el sitio web <strong>GasolineraHoy España</strong> (<a href="{BASE_URL}/">https://gasolinashoy.com</a>) es un portal informativo de consulta de precios de carburantes en España.</p>
<h2>Contacto del titular</h2>
<p>Correo electrónico de contacto: <a href="mailto:contacto@gasolinashoy.com">contacto@gasolinashoy.com</a>.</p>
<h2>Carácter informativo de los precios</h2>
<p>Los precios, ubicaciones y horarios mostrados proceden del registro público oficial del Ministerio para la Transición Ecológica y el Reto Demográfico (MITERD). GasolineraHoy España reproduce dichos datos con carácter meramente informativo y orientativo. El precio vinculante en el momento del repostaje es siempre el exhibido en el surtidor de cada estación de servicio.</p>
<h2>Propiedad intelectual y enlaces externos</h2>
<p>El diseño, código fuente y estructura de datos del comparador pertenecen a GasolineraHoy España. Los botones de navegación GPS enlazan con servicios externos de mapas (Google Maps y Apple Maps), sujetos a sus propios términos de uso.</p>
<h2>Legislación aplicable</h2>
<p>Las presentes condiciones se rigen por la normativa española vigente.</p>"""
        ),
        "privacidad.html": (
            "Política de Privacidad",
            "Política de Privacidad de GasolineraHoy España, geolocalización en navegador y Google AdSense.",
            """<p>En <strong>GasolineraHoy España</strong> respetamos tu privacidad. Este sitio web funciona de forma estática y no requiere registro de usuarios ni almacena bases de datos personales en servidor.</p>
<h2>1. Responsable y contacto</h2>
<p>Para cualquier cuestión relacionada con la protección de datos personales puedes dirigirte a <a href="mailto:contacto@gasolinashoy.com">contacto@gasolinashoy.com</a>.</p>
<h2>2. Datos de ubicación («Cerca de mí»)</h2>
<p>Si pulsas el botón opcional <em>«Cerca de mí»</em>, tu navegador solicita permiso para leer tus coordenadas aproximadas exclusivamente de forma local (client-side) con el único fin de redirigirte a la página de tu municipio o provincia más cercana. Tus coordenadas nunca se envían ni se almacenan en nuestros servidores.</p>
<h2>3. Cookies publicitarias de terceros y Google AdSense</h2>
<p>Este sitio web puede mostrar anuncios gestionados por <strong>Google AdSense</strong> y proveedores publicitarios terceros:</p>
<ul>
  <li>Los proveedores terceros, incluido Google, utilizan cookies (como la cookie de DoubleClick / Google AdSense) para publicar anuncios basados en las visitas anteriores del usuario a este sitio web o a otros sitios web en Internet.</li>
  <li>El uso de cookies publicitarias permite a Google y a sus socios mostrar anuncios personalizados basados en la navegación del usuario, o anuncios no personalizados si el usuario rechaza dichas cookies.</li>
  <li>Los usuarios pueden inhabilitar la publicidad personalizada en cualquier momento visitando la <a href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer">Configuración de anuncios de Google</a> o a través de <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener noreferrer">aboutads.info</a>.</li>
</ul>
<h2>4. Derechos del usuario (RGPD)</h2>
<p>De conformidad con el Reglamento General de Protección de Datos (RGPD) y la LOPDGDD, si nos escribes por correo electrónico puedes ejercer tus derechos de acceso, rectificación, supresión, limitación y oposición escribiendo a <a href="mailto:contacto@gasolinashoy.com">contacto@gasolinashoy.com</a>.</p>"""
        ),
        "cookies.html": (
            "Política de Cookies",
            "Política de Cookies de GasolineraHoy España y gestión de preferencias de consentimiento.",
            """<p>Esta Política de Cookies explica qué tecnologías de almacenamiento local y cookies utiliza <strong>GasolineraHoy España</strong> y cómo puedes aceptarlas, rechazarlas o configurarlas en cualquier momento.</p>
<h2>Tipos de cookies y almacenamiento utilizados</h2>
<ul>
  <li><strong>Almacenamiento técnico esencial (<code>localStorage</code>):</strong> guardamos la clave <code>gh_cookie_consent</code> en tu navegador para recordar si has aceptado o rechazado el aviso de cookies y no volver a mostrarlo en cada página.</li>
  <li><strong>Cookies publicitarias y de medición de terceros (Google AdSense):</strong> si aceptas las cookies en el banner inferior, Google y sus socios pueden utilizar cookies para medir impresiones, limitar la frecuencia y personalizar la publicidad mostrada.</li>
</ul>
<h2>Gestionar tu consentimiento</h2>
<p id="cookie-consent-status" style="font-weight:600;color:#14161B;">Estado actual: comprobando...</p>
<div style="display:flex;gap:10px;flex-wrap:wrap;margin:12px 0 18px;">
  <button type="button" class="fuel-btn active" onclick="setGhCookie('accepted')">Aceptar cookies</button>
  <button type="button" class="fuel-btn" onclick="setGhCookie('rejected')">Rechazar no esenciales</button>
  <button type="button" class="fuel-btn" onclick="openGhCookieBanner()">Mostrar banner</button>
</div>
<h2>Desactivación desde tu navegador</h2>
<p>También puedes bloquear o eliminar las cookies desde la configuración de privacidad de Chrome, Safari, Firefox o Microsoft Edge. Para más información sobre el tratamiento de datos publicitarios consulta nuestra <a href="privacidad.html">Política de Privacidad</a>.</p>"""
        ),
    }
    for lfile, (ltitle, ldesc, lbody) in legal_pages.items():
        lcanon = f"{BASE_URL}/{lfile}"
        lhtml = f"""{head_html(f"{ltitle} — GasolineraHoy España", ldesc, lcanon, prefix="")}
<body>{topbar_html(prefix="")}
<main class="wrap" style="padding:26px 18px;">
  <article class="legal-card">
    <h1>{ltitle}</h1>
    {lbody}
    <p style="margin-top:24px;"><a href="index.html">← Volver al buscador nacional</a></p>
  </article>
</main>
{footer_html(fecha_api, prefix="")}
{cookie_banner_html(prefix="")}
<script src="assets/app.js?v={ASSET_VER}"></script>
</body></html>"""
        with open(os.path.join(OUT_DIR, lfile), "w", encoding="utf-8") as f:
            f.write(lhtml)
        urls.append(lcanon)

    ads_txt_path = os.path.join(OUT_DIR, "ads.txt")
    should_write_ads = not os.path.exists(ads_txt_path)
    if not should_write_ads:
        with open(ads_txt_path, "r", encoding="utf-8") as f:
            if "pub-0000000000000000" in f.read():
                should_write_ads = True
    if should_write_ads:
        with open(ads_txt_path, "w", encoding="utf-8") as f:
            f.write(
                "# GasolineraHoy (gasolinashoy.com) - Google AdSense ads.txt\n"
                "# Sustituye pub-0000000000000000 por tu ID de editor real de Google AdSense (ca-pub-XXXXXXXXXXXXXXXX)\n"
                "google.com, pub-0000000000000000, DIRECT, f08c47fec0942fa0\n"
            )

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

    print(f"[gasolinerahoy] Generadas {len(urls)} páginas HTML (1 portada + {len(top_provincias)} provincias + {len(top_municipios)} municipios + {len(legal_pages)} páginas legales/editoriales) en {OUT_DIR}")


if __name__ == "__main__":
    from actualizar_precios import descargar_estaciones
    generar_sitio(descargar_estaciones())
