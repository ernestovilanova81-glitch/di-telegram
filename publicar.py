"""Publica el siguiente link de cola.json en el canal de Telegram y avanza posicion.txt."""
import html, json, os, re, sys, urllib.parse, urllib.request

# Quita espacios o saltos de línea pegados por accidente en los secretos
TOKEN = re.sub(r"\s+", "", os.environ["TELEGRAM_TOKEN"])
CHAT = re.sub(r"\s+", "", os.environ["TELEGRAM_CHAT"])

cola = json.load(open("cola.json", encoding="utf-8"))
pos = int(open("posicion.txt").read().strip() or 0)
if pos >= len(cola):
    print("Cola terminada: no hay nada que publicar."); sys.exit(0)

it = cola[pos]
texto = f"<b>{html.escape(it['title'])}</b>\n\n🔗 {it['url']}\n\n#{it['cat']} #ElSalvador"
datos = urllib.parse.urlencode({"chat_id": CHAT, "text": texto, "parse_mode": "HTML"}).encode()
url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
r = json.load(urllib.request.urlopen(url, datos, timeout=30))
if not r.get("ok"):
    print("Error de Telegram:", r); sys.exit(1)
open("posicion.txt", "w").write(str(pos + 1))
print(f"Publicado {pos + 1}/{len(cola)}: {it['title']}")
