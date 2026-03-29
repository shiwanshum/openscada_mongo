#!/bin/bash
set -e

export MONGO_URI=mongodb://mongo:27017
export MONGO_DB=openscada

echo "MONGO_URI in entrypoint: $MONGO_URI"
echo "MONGO_DB in entrypoint: $MONGO_DB"

echo "Waiting for MongoDB..."
for i in {1..60}; do
    if python -c "import pymongo; client = pymongo.MongoClient('mongodb://mongo:27017', serverSelectionTimeoutMS=2000); client.server_info()" 2>/dev/null; then
        echo "MongoDB is ready!"
        break
    fi
    echo "Waiting for MongoDB..."
    sleep 1
done

echo "Running migrations with MONGO_URI=$MONGO_URI..."
python manage.py migrate --settings=openscada.settings.dev

echo "Starting Django server..."
python manage.py runserver 0.0.0.0:8000 --settings=openscada.settings.dev
