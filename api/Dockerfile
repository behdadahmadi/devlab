#Stage 1 - builder
FROM python:3.13-slim AS builder

#Setting environment
ENV PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

#Creating a virtual environment and set the main path
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"


#Installing dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt


#Stage 2 - runtime
FROM python:3.13-slim AS runtime

LABEL org.opencontainers.image.source="https://github.com/behdadahmadi/devlab" \
      org.opencontainers.image.description="devlab Django REST API"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/opt/venv/bin:$PATH"

RUN useradd --create-home --uid 10001 appuser
WORKDIR /app

#Only the installed packages come from the builder
COPY --from=builder /opt/venv /opt/venv

#Code, owned by appuser instead of root
COPY --chown=appuser:appuser . .

USER appuser
EXPOSE 8000

#Docker checks this every 15 s
HEALTHCHECK --interval=15s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/api/health/', timeout=2)"

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--access-logfile", "-"]