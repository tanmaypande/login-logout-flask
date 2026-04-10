from flask import Flask, render_template, request, redirect, url_for, session, Response
app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == 'password':
            session['user'] = username
            return redirect (url_for('welcome'))
        else:
            return Response("invalid crendentials. try again", mimetype ="text/plain")
    return '''
    <h2>login page</h2>
    <form method="post">
    username : <input type="text" name="username"><br>
    password : <input type="password" name="password"><br>
    <input type="submit" value="login">
    </form>
    '''
#welcome page
@app.route('/welcome')
def welcome():
    if "user" in session:
        return f'''
        <h2>welcome {session['user']}!</h2>
        <a href={url_for('logout')}>logout</a>'''
    return redirect(url_for('login'))
#logout
@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect(url_for('login'))