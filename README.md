# DevOps Portfolio — v2

A static learning portfolio for cloud, automation and application operations. Completed production infrastructure is not claimed.

## Run locally

Requires Python 3 (no packages or secrets required).

```sh
python -m http.server 8000
```

Open http://localhost:8000.

## Architecture

Browser → static HTML and CSS. No application server, database, payment processing, authentication or form collection. Contact is via the public GitHub profile.

## Verify

```sh
python -m unittest discover -s tests -v
```

Checks cover sensitive form removal, simulated handlers, local links/assets and accessibility basics. Browser/device checks and external link availability must be verified separately.

## Deployment

Serve the repository as static files from the reviewed branch. Do not publish or merge until regression checks and browser review pass. No paid resources are required to run locally.

## Project status

- WeatherIQ: linked repository; live deployment not verified by this project.
- DevOps portfolio: v2 static redesign.
- Docker, AWS, CI/CD and monitoring labs: planned; add evidence and cleanup instructions as each lab is completed.

## Security

No credentials or card data should be entered, stored or committed. The old main branch and history still require review before public deployment. Rotate any actual secrets discovered in history; never commit personal or client data.
