# di-telegram

Publica automáticamente en el canal de Telegram de Digital Insights un link cada 15 minutos (6:00 a.m. a 6:45 p.m., hora de El Salvador).

- `cola.json`: lista del día (titular, link, sección).
- `posicion.txt`: cuántos links ya se publicaron.
- `publicar.py`: publica el siguiente.
- Secretos: `TELEGRAM_TOKEN`, `TELEGRAM_CHAT`.

Para pausar: pestaña **Actions** → "Publicar en Telegram" → **Disable workflow**.
