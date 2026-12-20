# Flask on AWS Lambda

A small Flask app for testing an AWS Lambda deployment. A single route, `GET /`, renders `hello.html` so you can compare the page served locally with the one returned by your deployed endpoint.

## Run locally

From the project root, install the dependencies and start Flask.

```bash
python -m pip install -r requirements.txt
python -m flask --app application:application run
```

Open [http://127.0.0.1:5000/](http://127.0.0.1:5000/) and check that the page loads.

## Test the Lambda deployment

The local command starts Flask on your machine. To test Lambda, first deploy the app with a handler or adapter that forwards HTTP requests to the Flask object named `application` in `application.py`. Include `hello.html` in the deployment package.

Replace the URL below with the deployed root endpoint and run the request.

```bash
curl -i "https://your-endpoint.example.com/"
```

Expect **HTTP 200** and the same HTML you saw locally. To verify that a new deployment is live, change a heading in `hello.html`, redeploy, and check for the updated heading in the response.

## Where to look if the responses differ

[application.py](application.py) defines the Flask object and [templates/hello.html](templates/hello.html) provides the response body. If the deployed URL returns a routing error, check the HTTP path forwarded by the adapter. If Flask reports a missing template, inspect the deployment package for the `templates/` directory.

---

**Topics** · [python](https://github.com/topics/python) · [flask](https://github.com/topics/flask) · [aws-lambda](https://github.com/topics/aws-lambda) · [serverless](https://github.com/topics/serverless)
