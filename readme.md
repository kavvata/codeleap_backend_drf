<h1 align="center" id="title">Career Posts API</h1>

<p id="description">A RESTful API for managing career posts with full CRUD operations, built with Django and Django REST Framework.</p>

<p align="center"><img src="https://img.shields.io/github/issues/kavvata/codeleap_backend_drf" alt="shields"><img src="https://img.shields.io/github/stars/kavvata/codeleap_backend_drf?style=flat" alt="shields"><img src="https://img.shields.io/github/license/kavvata/codeleap_backend_drf" alt="shields"><img src="https://img.shields.io/github/check-runs/kavvata/codeleap_backend_drf/main" alt="shields"></p>

<h2>🛠️ Installation steps</h2>

To run this API locally:

<p>1. Env configuration:</p>

```
cp .env-example .env
```

<p>2. Build docker images:</p>

```
make build
```

<p>3. Run containers:</p>

```
make up
```

<h2>🧪 Tests</h2>

1. Install dev dependencies with `pipenv`:

```
pipenv install && pipenv install --dev
```

2. Run tests with `pytest`:

```
pytest --maxfail=1 --disable-warnings -q
```

<h2>💻 Built with</h2>

Technologies used in this project:

- Django
- Django Rest Framework
- Docker
