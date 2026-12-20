import os
import uuid
from datetime import datetime, timezone

import boto3
from flask import Flask, jsonify, redirect, render_template_string, request

app = Flask(__name__)

TABLE_NAME = os.getenv("DYNAMODB_TABLE", "")

local_tasks = [
    {"id": "demo-1", "title": "Create Terraform infrastructure", "status": "open"},
    {"id": "demo-2", "title": "Deploy application to AWS ECS", "status": "open"},
]


def get_table():
    dynamodb = boto3.resource(
        "dynamodb",
        region_name=os.getenv("AWS_REGION", "us-east-1")
    )
    return dynamodb.Table(TABLE_NAME)


def load_tasks():
    if not TABLE_NAME:
        return local_tasks

    table = get_table()
    response = table.scan()
    items = response.get("Items", [])

    while "LastEvaluatedKey" in response:
        response = table.scan(
            ExclusiveStartKey=response["LastEvaluatedKey"]
        )
        items.extend(response.get("Items", []))

    return items


def save_task(title):
    task = {
        "id": str(uuid.uuid4()),
        "title": title,
        "status": "open",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    if TABLE_NAME:
        get_table().put_item(Item=task)
    else:
        local_tasks.append(task)

    return task


@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>DevOps Task Board</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 700px;
                margin: 60px auto;
                padding: 20px;
                background: #f5f7fa;
            }
            .card {
                background: white;
                padding: 30px;
                border-radius: 12px;
            }
            h1 { color: #2563eb; }
            input { padding: 10px; width: 65%; }
            button {
                padding: 10px 18px;
                background: #2563eb;
                color: white;
                border: 0;
                border-radius: 5px;
            }
            li { padding: 10px; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>DevOps Task Board</h1>
            <p>Terraform + Docker + ECS Fargate</p>

            <form action="/tasks" method="POST">
                <input name="title"
                       maxlength="120"
                       placeholder="New task"
                       required>
                <button type="submit">Add Task</button>
            </form>

            <h3>Tasks:</h3>
            <ul>
            {% for task in tasks %}
                <li>{{ task.title }}</li>
            {% endfor %}
            </ul>

            <p>Database: {{ backend }}</p>
            <p>Application status: Running</p>
        </div>
    </body>
    </html>
    """,
    tasks=load_tasks(),
    backend="DynamoDB" if TABLE_NAME else "Local memory")


@app.route("/tasks", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()

    if not title or len(title) > 120:
        return "Invalid task title", 400

    save_task(title)
    return redirect("/")


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/api/tasks", methods=["GET", "POST"])
def tasks_api():
    if request.method == "GET":
        return jsonify(load_tasks())

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    title = data.get("title", "")

    if not isinstance(title, str):
        return jsonify({"error": "Invalid title"}), 400

    title = title.strip()

    if not title or len(title) > 120:
        return jsonify({"error": "Invalid title"}), 400

    task = save_task(title)
    return jsonify(task), 201


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
