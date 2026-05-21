from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db =    SQLAlchemy(app)

class Todo(db.Model):
    sno=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(200),nullable=False)
    desc=db.Column(db.String(500),nullable=False)
    date_created=db.Column(db.DateTime,default=datetime.utcnow)

    def __repr__(self) ->str:
        return f"{self.sno} - {self.title}"

@app.route("/" , methods=["GET","POST"])
def home():
    if request.method == "POST":
        title=request.form['title']
        dese=request.form['desc']
        todo = Todo(title = title, desc = dese)
        db.session.add(todo)
        db.session.commit()
    allTodo = Todo.query.all()
    return render_template("home.html" , allTodo=allTodo)

@app.route('/delete/<int:sno>')
def delete(sno):
    todo = Todo.query.filter_by(sno=sno).first()
    # yaha pe humne filter_by ka use kiya hai jisme humne sno ko filter kiya hai aur first() ka use kiya hai taki hume ek hi record mile
   
    db.session.delete(todo)
    db.session.commit()

    return redirect("/")
    

@app.route("/update/<int:sno>", methods=["GET","POST"])
def update(sno):
    if request.method == "POST":
        title = request.form['title']
        desc = request.form['desc']
        todo = Todo.query.filter_by(sno=sno).first()
        todo.title = title
        todo.desc = desc
        db.session.commit()
        return redirect("/")
    allTodo = Todo.query.filter_by(sno=sno).first()
  
    return render_template("update.html" , allTodo=allTodo)


if __name__ == "__main__":
    with app.app_context(): 
        db.drop_all()  # 👈 yaha context activate hoga
        db.create_all()
    app.run(debug=False)    