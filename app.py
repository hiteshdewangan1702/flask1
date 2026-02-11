from flask import Flask, render_template
#creare object to the class Flask
a = Flask(__name__)#__name__ represent the file name app.py
#now we need to create the routes nd routes are used to navigate from one page to another
#create route with object name
@a.route("/")# "/"indicates opening or home page or main page
#for every route we need to create a function
def home():
    return render_template('index.html')
@a.route("/about")
def work():
    return render_template('about.html')
@a.route("/design")
def design():
    return render_template('login.html')
#now we need to run the server, 
#before running the server we need to check if this file is main file or working file or not
if __name__ == "__main__":
    a.run(port = 5001, debug=True) 
