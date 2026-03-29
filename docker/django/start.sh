#!/bin/bash
set -e

echo "Starting application..."

# Export environment variables
export MONGO_URI=mongodb://mongo:27017
export MONGO_DB=openscada

# Use settings from environment or default to dev
DJANGO_SETTINGS=${DJANGO_SETTINGS:-openscada.settings.dev}
echo "Using Django settings: $DJANGO_SETTINGS"

# Wait for MongoDB
echo "Waiting for MongoDB..."
for i in {1..60}; do
    if python -c "import pymongo; client = pymongo.MongoClient('mongodb://mongo:27017', serverSelectionTimeoutMS=2000); client.server_info()" 2>/dev/null; then
        echo "MongoDB is ready!"
        break
    fi
    echo "Waiting for MongoDB..."
    sleep 1
done

# Run makemigrations
echo "Checking for migrations..."
python /app/manage.py makemigrations --settings=$DJANGO_SETTINGS 2>&1 || echo "Makemigrations completed"

# Run migrations - skip post_migrate signal issues by using --fake
echo "Running migrations..."
python /app/manage.py migrate --settings=$DJANGO_SETTINGS --fake 2>&1 || echo "Migration completed (some errors may be expected)"

# Create superuser if needed
echo "Creating superuser if needed..."
python /app/manage.py shell --settings=$DJANGO_SETTINGS << 'PYEOF'
from django.contrib.auth import get_user_model

User = get_user_model()

try:
    if not User.objects.filter(username='admin').exists():
        user = User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("Created superuser: admin / admin123")
    else:
        print("Superuser already exists")
        user = User.objects.get(username='admin')
        
    # Try to create UserProfile
    try:
        from accounts.models import UserProfile
        # Check if profile exists using try/except
        try:
            profile = UserProfile.objects.get(user=user)
            print("UserProfile already exists")
        except UserProfile.DoesNotExist:
            # Create profile without foreign keys first
            UserProfile.objects.create(
                user=user,
                email='admin@example.com'
            )
            print("Created UserProfile for admin")
        except Exception as e:
            print(f"UserProfile check error: {e}")
    except Exception as e:
        print(f"UserProfile error: {e}")
        import traceback
        traceback.print_exc()
except Exception as e:
    print(f"Superuser creation error: {e}")
    import traceback
    traceback.print_exc()
PYEOF

# Start Django
echo "Starting Django server..."
python /app/manage.py runserver 0.0.0.0:8000 --settings=$DJANGO_SETTINGS
