"""Publica el siguiente link de cola.json en el canal de Telegram y avanza posicion.txt."""
import html, json, os, re, sys, urllib.error, urllib.parse, urllib.request

# Quita espacios o saltos de línea pegados por accidente en los secretos
TOKEN = re.sub(r"\s+", "", os.environ["TELEGRAM_TOKEN"])
CHAT = re.sub(r"\s+", "", os.environ["TELEGRAM_CHAT"])

# Solo publica de 6:00 a.m. a 6:59 p.m., hora de El Salvador (UTC-6, sin horario de verano)
from datetime import datetime, timedelta, timezone
hora_sv = datetime.now(timezone(timedelta(hours=-6))).hour
if not 6 <= hora_sv <= 18:
    print(f"Fuera de horario ({hora_sv}:xx en El Salvador): no se publica."); sys.exit(0)

cola = json.load(open("cola.json", encoding="utf-8"))
pos = int(open("posicion.txt").read().strip() or 0)
if pos >= len(cola):
    print("Cola terminada: no hay nada que publicar."); sys.exit(0)

it = cola[pos]
texto = f"<b>{html.escape(it['title'])}</b>\n\n🔗 {it['url']}\n\n#{it['cat']} #ElSalvador"
datos = urllib.parse.urlencode({"chat_id": CHAT, "text": texto, "parse_mode": "HTML"}).encode()
url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
try:
    r = json.load(urllib.request.urlopen(url, datos, timeout=30))
except urllib.error.HTTPError as e:
    detalle = e.read().decode("utf-8", "replace")
    if e.code in (401, 404):
        print("El token del bot no es válido. Revisa el secreto TELEGRAM_TOKEN (debe verse como 123456789:ABC...).")
    elif e.code in (400, 403):
        print("Telegram rechazó el canal. Revisa TELEGRAM_CHAT y que el bot siga como administrador.")
    print("Respuesta de Telegram:", e.code, detalle); sys.exit(1)
if not r.get("ok"):
    print("Error de Telegram:", r); sys.exit(1)
open("posicion.txt", "w").write(str(pos + 1))
print(f"Publicado {pos + 1}/{len(cola)}: {it['title']}")
