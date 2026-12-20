from flask import Flask, render_template

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

application = Flask(__name__)

@application.route('/')
def index():
    return render_template('hello.html')

if __name__ == '__main__':
    application.run()
