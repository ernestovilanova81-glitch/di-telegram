# di-telegram

Publica en el canal de Telegram de Digital Insights un link cada 15 minutos, de 6:00 a.m. a 6:59 p.m. (hora de El Salvador). Lo dispara cron-job.org (tarea "TELEGRAM-DI").

- `cola.json`: lista del día (titular, link, sección).
- `posicion.txt`: cuántos links ya se publicaron.
- `publicar.py`: publica el siguiente.
- Secretos: `TELEGRAM_TOKEN`, `TELEGRAM_CHAT`.

Para pausar: pestaña **Actions** → "Publicar en Telegram" → **Disable workflow**.
