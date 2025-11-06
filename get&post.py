from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/settings',methods=['GET'])
def settings():
    return render_template('settings.html')

@app.route('/about', methods=['GET','POST'])
def about():
    if request.method=='POST':
        name=request.form['name']
        return f"Hello {name}"
    return render_template('about.html')

@app.route('/form',methods=['GET','POST'])
def form():
    if request.method=='POST':
        name=request.form['name']
        return f'Hello {name}!'
    return render_template('form.html')

@app.route('/submit',methods=['GET','POST'])
def submit():
    if request.method=='POST':
        name=request.form['name']
        return f'Hello {name}! 😁 '
    return render_template('form.html')

#  varirable rule

@app.route('/success/<int:score>')
def success(score):
    res=''
    if score>50:
        res='PASSED'
    else:
        res='FAILED'
    return render_template('result.html',results=res)


if __name__=='__main__':
    app.run(debug=True)