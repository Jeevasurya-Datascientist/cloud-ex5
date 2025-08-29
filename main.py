    from flask import Flask

    # If `entrypoint` is not defined in app.yaml, App Engine will look for an app
    # called `app` in `main.py`.
    app = Flask(__name__)

    @app.route('/')
    def hello():
        """Return a friendly HTTP greeting."""
        return '<h1>Hello from Google App Engine!</h1><p>This is my first PaaS web application.</p>'

    if __name__ == '__main__':
        # This is used when running locally only. When deploying to App Engine,
        # a production-grade Gunicorn web server will be used.
        app.run(host='127.0.0.1', port=8080, debug=True)