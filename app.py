from flask import Flask,request,render_template,redirect,url_for,flash
import sqlite3

def get_db():
    conn=sqlite3.connect("students.db")
    conn.row_factory=sqlite3.Row
    return conn
def init_db():
    conn=get_db()
    conn.execute("""
    create table if not exists students(
    id integer primary key autoincrement,
    name text not null,
    email text not null,
    branch text not null
    )""")
    conn.commit()
    conn.close()

app=Flask(__name__)
app.secret_key="mysecretkey123"
@app.route('/')
@app.route('/home')
def home():
    return render_template("home.html", name="Josna")
@app.route('/about')
def about():
    return render_template("about.html", name="Josna")
@app.route('/contact')
def contact():
    return render_template("contact.html", name="Josna")

@app.route('/user/<name>')
def user(name):
    return render_template("user.html", name=name)
@app.route('/square/<int:num>')
def square(num):
    return render_template("square.html", num=num)  
@app.route('/add-old', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        return "You sent data using POST method"
    return "You accessed the add page using GET method"
@app.route('/multiply/<int:a>/<int:b>')
def multiply(a,b):
    return render_template("multiply.html", a=a, b=b)
@app.route("/hello/<name>")
def hello(name):
    return render_template("index.html", name=name)
@app.route("/subjects")
def subjects():
    subject_list = ["Math", "Science", "English", "History","telugu"]
    return render_template("subjects.html", subjects=subject_list)
@app.route("/marks")
def marks():
    marks_list = [85, 90, 78, 92, 88]
    return render_template("marks.html",marks=marks_list) 
@app.route("/form",methods=['GET','POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        branch = request.form['branch']
        return render_template("result.html", name=name, email=email, branch=branch)
    return render_template("form.html")
@app.route("/go-home")
def go_home():
    return redirect(url_for('home'))
@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        text = request.form['text']
        if text.strip()== "":
            flash("Thank you for your feedback!")
            return redirect(url_for("feedback"))
        flash("Thank you for your feedback!")
        return redirect(url_for("home"))
    return render_template("feedback.html")
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404
@app.route("/add",methods=["GET","POST"])
def add_student():
    if request.method=="POST":
        name=request.form["name"]
        email=request.form["email"]
        conn=get_db()
        conn.execute("insert into students(name,email)values(?,?)",(name,email))
        conn.commit()
        conn.close()
        flash("Student added!")
        return redirect(url_for("students"))
    return render_template("add.html")
@app.route("/students")
def students():
    conn=get_db()
    all_students=conn.execute("select *from students").fetchall()
    conn.close()
    return render_template("students.html",students=all_students)
@app.route("/edit/<int:id>",methods=["GET","POST"])
def edit_student(id):
    conn=get_db()
    student=conn.execute("select *from students where id=?",(id,)).fetchone()
    if student is None:
        flash("Student not found!")
        return redirect(url_for("students"))
    if request.method=="POST":
        name=request.form["name"]
        email=request.form["email"]
        conn.execute("update students set name=?,email=? where id=?",(name,email,id))
        conn.commit()
        conn.close()
        flash("Student updated!")
        return redirect(url_for("students"))
    conn.close()
    return render_template("edit.html",student=student)
@app.route("/delete/<int:id>",methods=["POST"])
def delete_student(id):
    conn=get_db()
    #student=conn.execute("select *from students where id=?",(id,)).fetchone()
    #if student is None:
     #   flash("Student not found!")
      #  return redirect(url_for("students"))
    conn.execute("delete from students where id=?",(id,))
    conn.commit()
    conn.close()
    flash("Student deleted!")
    return redirect(url_for("students"))
if __name__ == '__main__':
    init_db()
    app.run(debug=True)