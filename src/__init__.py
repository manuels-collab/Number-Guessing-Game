import os
from dotenv import load_dotenv

from flask import Flask, render_template

load_dotenv()

def create_app(test_config=None):
    app =Flask(__name__, instance_relative_config=True)

    app.config.from_mapping(
        SECRET_KEY=os.getenv("SECRET_KEY")
    )

    if test_config is None:
        app.config.from_pyfile("config.py", silent=True)
    else:
        app.config.from_mapping(test_config)

    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    from.route import bp
    app.register_blueprint(bp)

    return app