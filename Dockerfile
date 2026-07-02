FROM python:3.12.10-alpine

RUN apk add --no-cache \
    gcc \
    musl-dev \
    postgresql-dev \
    libffi-dev

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src

RUN apk del gcc musl-dev libffi-dev

CMD ["python", "-m", "src"]
