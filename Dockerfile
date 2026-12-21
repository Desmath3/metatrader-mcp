FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY stdio/ /app/
RUN pip install --no-cache-dir . \
    && python -m compileall -q /usr/local/lib/python3.12/site-packages/tickwire_mcp \
    && useradd --system --uid 10001 --home /nonexistent --shell /usr/sbin/nologin tickwire

USER tickwire
ENTRYPOINT ["tickwire-mcp"]
CMD ["stdio"]

LABEL org.opencontainers.image.title="Tickwire MCP server" \
      org.opencontainers.image.description="MetaTrader 4 and 5 MCP server using the hosted Tickwire agent API" \
      org.opencontainers.image.source="https://github.com/Desmath3/metatrader-mcp" \
      org.opencontainers.image.licenses="MIT"
