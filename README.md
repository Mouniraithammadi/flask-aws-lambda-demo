# Minimal Flask Template App

Follow a browser request from the root URL to a rendered HTML template. The app exposes a Flask object named `application` in `application.py`.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m flask --app application:application run
```

Open http://127.0.0.1:5000/ and look for the page rendered from `hello.html`. Edit a heading in the template and reload to see the change.
