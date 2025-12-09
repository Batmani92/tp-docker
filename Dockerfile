# Image de base légère
FROM python:3.11-alpine

# Installer l'outil nécessaire au healthcheck (curl)
RUN apk add --no-cache curl

# Créer un utilisateur non-root
RUN addgroup -S appgroup && adduser -S appuser -G appgroup

# Répertoire de travail
WORKDIR /app

# Installer les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code
COPY . .

# Préparer le dossier logs (seul en écriture)
RUN mkdir -p /app/logs && chown -R appuser:appgroup /app/logs \
 && chmod -R 755 /app && chmod -R 777 /app/logs

# Variable d'environnement pour le port (par défaut 5000)
ENV API_PORT=5000

# Exposer le port interne (informatif)
EXPOSE ${API_PORT}

# Exécuter en utilisateur non-root
USER appuser

# Démarrer l'API
CMD ["sh", "-c", "python api.py"]

# Healthcheck utilisant la variable $API_PORT interprétée par le shell
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD sh -c "curl -fsS http://localhost:$API_PORT/health >/dev/null || exit 1"

