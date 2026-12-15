FROM python:3.12-slim

WORKDIR /app
COPY --chmod=644 main.py .

ENV PORT=8000
EXPOSE 8000

USER 1001

CMD ["python", "main.py"]