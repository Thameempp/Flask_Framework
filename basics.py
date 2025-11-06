from flask import Flask

app = Flask(__name__)   # an instance of flask class ; which is the WSGI(Web Server Gateway Interface)

@app.route("/")
def welcome():
    return "Welcome to this best Flask course. This should be be an amazing course"

@app.route("/index")
def next_page():
    return "welcome to new page"

if __name__=="__main__":
    app.run(debug=True)