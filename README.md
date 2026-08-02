# Baetekaf Static Website

This repository contains the static RTL Persian website for the مرکز مدیریت و هماهنگی مراسمات اعتکاف کشور.

## Project structure

```text
.
├── index.html              # Landing page
├── hami.html               # Supporters/sponsors page
├── tamas.html              # Contact page
├── daneshjo-amoz.html      # Student registration/information page
├── *.css                   # Page-specific and shared styles
├── images/                 # Site imagery and hover states
├── base/                   # jQuery UI theme assets
└── .github/                # CI, issue templates, and PR template
```

## Local development

Because the site uses static HTML, CSS, JavaScript, and image assets, it can be served by any static web server:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Quality checks

Run the lightweight repository checks before opening a pull request:

```bash
python3 scripts/validate_static_site.py
```

The validator checks that HTML files include baseline metadata and do not reference missing local assets.

## Architecture notes

The current application was generated as fixed-position static pages. The first refactor phase preserves that behavior while adding governance, validation, and low-risk HTML improvements. Future phases should progressively extract shared layout/navigation, replace legacy jQuery dependencies, and introduce responsive layout primitives.
