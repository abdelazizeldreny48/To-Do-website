from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# مسار قاعدة البيانات
basedir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + db_path
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# موديل المهمة
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    done = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Task {self.content}>'

# إنشاء قاعدة البيانات لو مش موجودة
with app.app_context():
    db.create_all()

# الصفحة الرئيسية
@app.route("/")
def home():
    tasks = Task.query.all()
    return render_template("index.html", tasks=tasks)

# إضافة مهمة جديدة
@app.route("/add", methods=["POST"])
def add_task():
    task_content = request.form.get("task")
    if task_content:
        new_task = Task(content=task_content)
        db.session.add(new_task)
        db.session.commit()
    return redirect("/")

# تعليم المهمة كمكتملة / إلغاء المكتملة
@app.route("/done/<int:id>")
def mark_done(id):
    task = Task.query.get_or_404(id)
    task.done = not task.done
    db.session.commit()
    return redirect("/")

# حذف مهمة
@app.route("/delete/<int:id>")
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    # شغل على كل الواجهات
    app.run(debug=True, host="0.0.0.0", port=5000)

