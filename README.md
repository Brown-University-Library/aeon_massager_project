# Aeon Massager

[Brief overview](#brief-overview) · [More info](#more-info) · [Local installation](#local-installation) · [Usage](#usage) · [Tests](#tests) · [Primary dependencies](#primary-dependencies)

## Brief overview

A small Django app that shortens long item titles before redirecting requests to the John Carter Brown Library's Aeon service.

Reason: When this was built, when Primo landed at an Aeon login page, extremely-long catalog titles would cause a 500-error when the user attempted to log-in. This solution: Point Primo instead to this webapp, which truncates the long title and lands the user at the Aeon login page. This webapp, and the truncation, is invisible to the user.

## More info

The app preserves query parameters, replacing an overlong `ItemTitle` with a shortened title ending in `...`. The length limit comes from `AEON_MASSAGER__TRUNCATE_LENGTH`.

## Local installation

Run these commands from the directory containing `manage.py`.

```sh
uv sync --locked --group local
cp -n example.env ../.env
uv run ./manage.py check
```

`uv` sets up the interpreter and installs the locked packages. The copy command creates a local settings file one directory above the checkout and preserves an existing file. Django reads that file on startup. Edit it to change the title length, log level, or other settings.

## Usage

Run `uv run ./manage.py runserver` from the checkout. In a second terminal, inspect a redirect with `curl`.

```sh
curl -s -D - -o /dev/null 'http://127.0.0.1:8000/handler/?ItemTitle=some%20title'
```

This sends a GET request to the local app and prints the HTTP 302 response headers. The `Location` header contains the Aeon URL and encoded query parameters. Add `-L` to follow the redirect and contact Aeon.

Application logging goes to standard error. Set `AEON_MASSAGER__LOG_LEVEL="DEBUG"` to see the query parameters and encoded redirect in the terminal.

## Tests

Run `uv run ./run_tests.py` from the checkout. To select one test, pass a Django test label, for example `uv run ./run_tests.py aeon_massager_app.tests.Url_Test.test_colon`. The tests use the local values in `example.env` and inspect redirect responses without following them.

## Primary dependencies

- **Django** handles routing, redirects, and tests. See [the URL definitions](config/urls.py), [views](aeon_massager_app/views.py), and [tests](aeon_massager_app/tests.py).
- **python-dotenv** reads the settings file before Django accesses its values. It replaces the shell-format loader in the [legacy requirements](config/requirements.pip). See [settings.py](config/settings.py).

`uv.lock` lists `asgiref`, `pytz`, and `sqlparse` as Django dependencies. The initial conversion pins them directly with `==` to reproduce the existing environment. All environments include `certifi`, a CA certificate bundle found in the production package list. Its use by this app is unconfirmed. The `local` and `staging` groups need no additional packages to run the tests. The legacy requirements mention two database drivers in comments. The app has no configured database.

**TODO after sustained use**

Review whether production needs `certifi`. Then reduce the main dependency list to the packages the application directly needs and use `package~=1.2.0`-style constraints for those packages. Keep the exact resolved versions in `uv.lock` and check each dependency group separately.
