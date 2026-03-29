FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

COPY ./requirements.txt /requirements.txt
RUN python -m pip install --upgrade pip
RUN pip install pymongo[srv]
RUN python -m pip install -r /requirements.txt

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY ./docker/django/entrypoint.sh /app/docker/django/entrypoint.sh
COPY ./docker/django/start.sh /app/docker/django/start.sh
RUN chmod +x /app/docker/django/entrypoint.sh /app/docker/django/start.sh

WORKDIR /app
