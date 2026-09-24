# Aeon Massager

## Brief overview

A small Django app that shortens long item titles before redirecting requests to the John Carter Brown Library's Aeon service.

Reason: When this was built, when Primo landed at an Aeon login page, extremely-long catalog titles would cause a 500-error when the user attempted to log-in. This solution: Point Primo instead to this webapp, which truncates the long title and lands the user at the Aeon login page. This webapp, and the truncation, is invisible to the user.

## More info

[Overview](#brief-overview) · [More info](#more-info) · [Local installation](#local-installation) · [Usage](#usage) · [Primary dependencies](#primary-dependencies)

The app preserves query parameters, replacing an overlong `ItemTitle` with a shortened title ending in `...`. The length limit comes from `AEON_MASSAGER__TRUNCATE_LENGTH`.

## Local installation

From this checkout, install [config/requirements.pip](config/requirements.pip) in a Python virtual environment. Export the environment variables required by [config/settings.py](config/settings.py). Also set `AEON_MASSAGER__ENV_SETTINGS_PATH` to a shell-format settings file; [config/wsgi.py](config/wsgi.py) loads its variables when the app starts.

## Usage

Run `python manage.py runserver` from the checkout. Send a GET request to `handler/` with the original query parameters. The app returns an HTTP 302 redirect; following it contacts Aeon.

Application logging goes to standard error. `AEON_MASSAGER__LOG_LEVEL` controls the level; the existing request messages require `DEBUG`. No log-path variable is needed. Messages include `params_query_dict_copy now,` and `encoded_qd,`.

## Primary dependencies

- **Django** — request routing, responses, settings, and tests; used in [config/urls.py](config/urls.py) and [aeon_massager_app/views.py](aeon_massager_app/views.py).
- **shellvars-py** — reads the shell-format settings file in [config/wsgi.py](config/wsgi.py).

Both are declared in `config/requirements.pip`. Its database-driver entries are commented out; no database is configured in the current settings.
