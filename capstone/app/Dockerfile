FROM python:3.11-slim

WORKDIR /app

COPY app.py .

ENV APP_ENV=production
ENV APP_VERSION=1.0.0
ENV APP_NAME="Capstone App"
ENV PORT=5000

EXPOSE 5000

HEALTHCHECK \
  --interval=30s \
  --timeout=10s \
  --start-period=10s \
  --retries=3 \
  CMD python -c \
  "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" \
  || exit 1

CMD ["python", "app.py"]