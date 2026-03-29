from .base import *

env_name = os.getenv('ENV_NAME', 'local')

if env_name == 'dev':
    from .dev import *
else:
    from .production import *
