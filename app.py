from flask import Flask, request, jsonify , render_template
from flask_mysqldb import MySQL
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

mysql = MySQL(app)

@app.route("/")
def home():
    return render_template("index.html")

# -----------------------------------
# GET /tasks – Retrieve all tasks
# -----------------------------------
@app.route("/tasks", methods=["GET"])
def get_tasks():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM tasks")
    rows = cur.fetchall()
    cur.close()

    tasks = []
    for row in rows:
        tasks.append({
            "id": row[0],
            "title": row[1],
            "description": row[2],
            "priority": row[3],
            "status": row[4],
            "created_at": str(row[5])
        })

    return jsonify(tasks), 200


# -----------------------------------
# POST /tasks – Create new task
# -----------------------------------
@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    title = data.get("title")
    description = data.get("description")
    priority = data.get("priority")
    status = data.get("status")

    if not title:
        return jsonify({"error": "Title is required"}), 400

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO tasks (title, description, priority, status) VALUES (%s, %s, %s, %s)",
        (title, description, priority, status)
    )
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Task created successfully"}), 201


# -----------------------------------
# PUT /tasks/<id> – Update task
# -----------------------------------
@app.route("/tasks/<int:id>", methods=["PUT"])
def update_task(id):
    data = request.get_json()

    title = data.get("title")
    description = data.get("description")
    priority = data.get("priority")
    status = data.get("status")

    cur = mysql.connection.cursor()

    cur.execute(
        """
        UPDATE tasks
        SET title=%s, description=%s, priority=%s, status=%s
        WHERE id=%s
        """,
        (title, description, priority, status, id)
    )

    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Task updated successfully"}), 200


# -----------------------------------
# DELETE /tasks/<id> – Delete task
# -----------------------------------
@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM tasks WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Task deleted successfully"}), 200


if __name__ == "__main__":
    app.run(debug=True)
