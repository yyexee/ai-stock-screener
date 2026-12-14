FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    YYEXE_DATA_DIR=/app/data

RUN useradd --uid 10001 --create-home --shell /usr/sbin/nologin yyexe \
    && mkdir -p /app/data \
    && chown -R yyexe:yyexe /app/data

WORKDIR /app

COPY pyproject.toml MANIFEST.in README.md SKILL.md .env.example LICENSE ./
COPY yyexe ./yyexe
COPY strategies ./strategies
COPY patterns ./patterns
COPY agents ./agents

RUN pip install --no-cache-dir .

USER yyexe

EXPOSE 8765

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8765/health', timeout=3)"

# Bind 0.0.0.0 inside the container so loopback host port publishing (-p 127.0.0.1:8765:8765)
# works with docker compose. HTTP Host-header allowlisting still restricts requests to loopback
# hostnames by default; for intentional remote/LAN access set YYEXE_ALLOWED_HOSTS and YYEXE_API_TOKEN.
CMD ["yyexe", "serve", "--host", "0.0.0.0", "--port", "8765"]
