from flask import Flask, render_template

#Creates a flask instance
app = Flask(__name__)

#Creates a route decorator
#/ just goes to the homepage
#http://127.0.0.1:5001/
@app.route('/')
def home():
    creators="Andrew Martin"
    basic_list=["Robotics", "HMI", 2000]

    return render_template("homepage.html", 
    given_list=basic_list,
    authors=creators)

#http://127.0.0.1:5001/user/Andrew
@app.route('/user/<name>')
def user(name):
    return render_template("user.html", user_name=name)

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == '__main__':
    app.run(debug=True)
