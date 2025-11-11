from flask import Flask, Response
import os

def create_app():
    app = Flask(__name__)

    @app.route('/')
    def index():
        name = os.getenv('APP_OWNER', 'Umair Gul')
        message = f"Welcome to {name}'s Kubernetes App!"
        return Response(message, mimetype='text/plain')

    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
