FROM python:3.12-alpine

RUN apk update && \
    apk upgrade && \
    rm -rf /var/cache/apk/*

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN addgroup -S appgroup && \
    adduser -S appuser -G appgroup

COPY --chown=appuser:appgroup app/ /app/

USER appuser

EXPOSE 5001

CMD ["python", "app.py"]
