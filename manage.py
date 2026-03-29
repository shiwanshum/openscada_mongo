#!/usr/bin/env python
import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "openscada.settings")
    # Compatibility shim: some third-party apps (e.g. djangorestframework-datatables
    # pinned in requirements.txt) still import `django.utils.six`, which was removed
    # in Django 4+. Expose the standalone `six` module under that dotted path so
    # those imports keep working on Django 6 without touching the vendor package.
    try:
        import six  # type: ignore
        import django.utils  # ensure the parent package is loaded
        sys.modules.setdefault("django.utils.six", six)
    except Exception:
        # If anything goes wrong we fall back to the default behaviour and let
        # Django raise a helpful import error instead of breaking app startup.
        pass
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)
