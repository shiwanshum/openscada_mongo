# OpenSCADA - Django SCADA Application

A modern SCADA (Supervisory Control and Data Acquisition) web application built with Django 6.0.2 and MongoDB.

## Technology Stack

| Component | Technology | Version |
|-----------|------------|---------|
| Framework | Django | 6.0.2 |
| Database | MongoDB | 7.0 |
| Cache | Redis | 5.0.3 |
| Authentication | JWT (PyJWT) | 2.8.0 |
| Python | Python | 3.12 |
| Task Queue | Celery | Latest |
| Frontend | Bootstrap + jQuery | 4.x / 3.x |
| MongoDB Backend | django-mongodb-backend | 6.0.0 |

## Project Components

The application consists of the following Django apps:

| App | Purpose |
|-----|---------|
| `Dashboard` | Main dashboard and project/facility/equipment management |
| `accounts` | User authentication and profile management |
| `configuration` | System configuration and settings |
| `TagDatabase` | Tag/point database management |
| `alarm` | Alarm management and handling |
| `quality` | Quality monitoring and reporting |
| `reports` | Report generation |
| `documents` | Document management |
| `api` | REST API endpoints |
| `scada` | SCADA visualization and control |
| `qr` | QR code generation and scanning |
| `data_logs` | Historical data logging |
| `alert` | Alert/notification system |

## Prerequisites

### System Requirements

- **OS**: Ubuntu 20.04+ / Debian 11+ / CentOS 8+
- **RAM**: Minimum 4GB (8GB recommended)
- **CPU**: 2 cores minimum
- **Disk**: 20GB free space

### Required Software

- **Docker**: 20.10+
- **Docker Compose**: 2.0+
- **Git**: Latest version
- **Python**: 3.12 (included in Docker image)

### Network Ports

| Port | Service |
|------|---------|
| 8000 | Django Application |
| 27017 | MongoDB |
| 6379 | Redis |
| 8081 | Mongo Express (local only) |

## Pre-Configuration

### 1. Clone the Repository

```bash
git clone <repository-url>
cd openscada
```

### 2. Environment Variables (Optional)

Create a `.env` file in the project root:

```bash
# MongoDB Configuration
MONGO_URI=mongodb://mongo:27017
MONGO_DB=openscada

# Django Settings
DJANGO_SETTINGS=openscada.settings.dev  # or openscada.settings.production
SECRET_KEY=your-secret-key-here

# Admin User (will be created on first run)
ADMIN_USERNAME=admin
ADMIN_PASSWORD=admin123
ADMIN_EMAIL=admin@example.com
```

### 3. Directory Structure

```
openscada/
├── docker/
│   └── django/
│       └── Dockerfile
├── docker-compose.yml          # Production
├── docker-compose.local.yml    # Development
├── openscada/
│   ├── settings/
│   │   ├── base.py
│   │   ├── dev.py
│   │   └── production.py
│   ├── middleware.py
│   └── authentication.py
├── requirements.txt
├── manage.py
└── README.md
```

## Local Deployment Steps

### Quick Start

1. **Start the containers:**

```bash
# Using local configuration (with DEBUG=True, Mongo Express)
docker compose -f docker-compose.local.yml up -d --build
```

2. **Wait for services to start:**

```bash
# Wait about 30 seconds for migrations to complete
sleep 30
```

3. **Verify services are running:**

```bash
docker ps
```

4. **Access the application:**

| Service | URL |
|---------|-----|
| Django App | http://localhost:8000 |
| Mongo Express | http://localhost:8081 |
| Default Login | admin / admin123 |

### Initial Configuration Flow

After first login, you will be redirected to `/configurations/` to set up the system:

1. **Add Project** - Enter project name and TM number manually
2. **Add Facility** - Upload CSV file (see `db_data_csv/facilityname.csv` for format)
3. **Add Equipment List** - Upload CSV file (see `db_data_csv/equipmentlist.csv` for format)
4. **Add Tag List** - Upload CSV file (see `db_data_csv/equiptagslist.csv` for format)
5. **Select Dashboard Template** - Choose a template to display on the main dashboard

#### CSV File Formats

**Facility CSV** (`db_data_csv/facilityname.csv`):
```csv
project_name,facility_name,ip_address,remote_network
CHASSIS_LINE,AND_FAF2,192.168.1.50,False
```

**Equipment CSV** (`db_data_csv/equipmentlist.csv`):
```csv
equip_id,equip_name,facility,zone_of_facility,equip_type,active
CNV_STP_029,Conveyor Stoper29,CL_CONVEYOR,,Conveyor,True
```

**Tags CSV** (`db_data_csv/equiptagslist.csv`):
```csv
tag_address,tag_description,data_type,status_type,equip_id,facility_name,project_name
PXC_HWG_002_M8028_RUNNING,HWR GENERATOR RUNNING,bool,RUNNING,PXC_HWG_002,CL_PRETREATMENT,CHASSIS_LINE
```

After completing all steps and selecting a template, you will be redirected to the main dashboard.

### Manual Steps (If Needed)

1. **Run migrations:**

```bash
docker exec -it openscada-openscada-1 python manage.py migrate
```

2. **Create superuser:**

```bash
docker exec -it openscada-openscada-1 python manage.py createsuperuser
```

3. **Collect static files:**

```bash
docker exec -it openscada-openscada-1 python manage.py collectstatic --noinput
```

### Local Development Commands

```bash
# View logs
docker logs -f openscada-openscada-1

# Restart Django
docker restart openscada-openscada-1

# Access Django shell
docker exec -it openscada-openscada-1 python manage.py shell

# Stop containers
docker compose -f docker-compose.local.yml down
```

## Production Deployment Steps

### 1. Prepare Production Environment

```bash
# Clone and navigate to project
git clone <repository-url>
cd openscada
```

### 2. Update Production Settings

Edit `docker-compose.yml` if needed:

```yaml
environment:
  - DJANGO_SETTINGS=openscada.settings.production
  - SECRET_KEY=your-very-long-random-secret-key
  - ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

### 3. Start Production Services

```bash
# Start all services (no Mongo Express)
docker compose -f docker-compose.yml up -d --build
```

### 4. Verify Production Deployment

```bash
# Check container status
docker ps

# Check logs
docker logs openscada-openscada-1
```

### 5. Production Checklist

- [ ] Set `DEBUG=False` in production settings
- [ ] Configure proper `SECRET_KEY`
- [ ] Set `ALLOWED_HOSTS` to your domain
- [ ] Configure SSL/HTTPS (using reverse proxy like nginx)
- [ ] Set up regular database backups
- [ ] Configure log rotation
- [ ] Set up monitoring and alerts

## MongoDB Configuration

### Connection String Format

```
Development: mongodb://mongo:27017/openscada
Production:  mongodb://username:password@host:27017/openscada?authSource=admin
```

### Mongo Express Access (Local Only)

- URL: http://localhost:8081
- Username: admin
- Password: admin

### Database Collections

| Collection | Model |
|------------|-------|
| `auth_user` | User accounts |
| `accounts_userprofile` | User profiles |
| `configuration_projectname` | Projects |
| `configuration_facilityname` | Facilities |
| `configuration_equipmentlist` | Equipment |
| `configuration_equiptagslist` | Tags |

## Authentication

### JWT Authentication

The application uses JWT (JSON Web Tokens) for authentication:

- Token stored in HTTP-only cookie
- Token expiry: 7 days
- Algorithm: HS256

### Login Credentials

After first deployment, superuser is created:
- Username: `admin`
- Password: `admin123`

**Important:** Change the default password after first login!

## Troubleshooting

### Common Issues

1. **Container won't start:**
```bash
# Check logs
docker logs openscada-openscada-1

# Rebuild without cache
docker compose -f docker-compose.local.yml build --no-cache
```

2. **MongoDB connection error:**
```bash
# Check MongoDB status
docker exec openscada-mongo-1 mongosh --quiet openscada --eval 'db.version()'
```

3. **Migration errors:**
```bash
# Fake initial migrations
docker exec openscada-openscada-1 python manage.py migrate --fake-initial
```

4. **Static files not loading:**
```bash
# Collect static files
docker exec openscada-openscada-1 python manage.py collectstatic --noinput
```

### Health Check Endpoints

```bash
# Check if Django is running
curl http://localhost:8000/login/

# Check MongoDB connection
docker exec openscada-mongo-1 mongosh --quiet openscada --eval 'db.adminCommand("ping")'

# Check Redis connection
docker exec openscada-redis-1 redis-cli ping
```

## Project Structure

```
openscada/
├── accounts/               # User authentication
├── api/                   # REST API
├── alert/                 # Alert system
├── configuration/         # System configuration
├── Dashboard/            # Main dashboard
├── data_logs/            # Historical data
├── documents/            # Document management
├── openscada/            # Django project settings
│   ├── settings/
│   │   ├── base.py       # Base settings
│   │   ├── dev.py        # Development settings
│   │   └── production.py # Production settings
│   ├── middleware.py    # Custom middleware
│   └── authentication.py # JWT authentication
├── quality/              # Quality monitoring
├── reports/              # Report generation
├── scada/                # SCADA visualization
├── qr/                   # QR code functionality
├── scripts/              # Utility scripts
├── docker/               # Docker configuration
├── docker-compose.yml    # Production compose
├── docker-compose.local.yml # Local compose
├── requirements.txt      # Python dependencies
└── manage.py            # Django management
```

## License

This project is proprietary software. All rights reserved.

## Project configuration workflowSummary: 
The full configuration flow works correctly - http://localhost:8000/    Login → Configurations → Upload CSV files → Select Template → Dashboard.

