"""NorthCo Inventory - container edition for the Week 4 Azure Container Apps lab.

The product list is built in, so the container needs no database.
Settings (all optional):
  STUDENT_ID   shown on the page so each student's deployment is unique
  APP_VERSION  baked into the image at build time (v1, v2); v2 shows a sale banner

Azure Container Apps sets CONTAINER_APP_NAME, CONTAINER_APP_REVISION and
CONTAINER_APP_REPLICA_NAME in every container, so the page can show which
revision and replica answered the request.
"""
import os
import socket

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

APP_VERSION = os.environ.get("APP_VERSION", "v1")
STUDENT_ID = os.environ.get("STUDENT_ID", "not set")
APP_NAME = os.environ.get("CONTAINER_APP_NAME", "local")
REVISION = os.environ.get("CONTAINER_APP_REVISION", "local")
REPLICA = os.environ.get("CONTAINER_APP_REPLICA_NAME", socket.gethostname())

PRODUCTS = [
    {"name": "Adjustable Dumbbell Set", "desc": "5 to 50 lb, quick-change dial", "price": 249.99},
    {"name": "NorthCo Trail Jacket", "desc": "Water-resistant shell with packable hood", "price": 89.50},
    {"name": "Resistance Band Kit", "desc": "Five levels with door anchor and handles", "price": 24.99},
    {"name": "Performance Running Tee", "desc": "Moisture-wicking, reflective trim", "price": 29.00},
]
SALE_PERCENT = 20  # v2 only

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NorthCo Inventory {{ version }}</title>
<style>
  body { font-family: system-ui, sans-serif; margin: 0; background: #f4f6f8; color: #1d2733; }
  header { background: {{ '#7a1f2b' if sale else '#12355b' }}; color: #fff; padding: 20px 32px; }
  header h1 { margin: 0 0 4px; font-size: 28px; }
  header p { margin: 0; opacity: .85; }
  .banner { background: #ffd34d; color: #3b2a00; text-align: center; padding: 12px; font-weight: 700; font-size: 18px; }
  main { max-width: 900px; margin: 24px auto; padding: 0 16px; }
  .status { display: flex; flex-wrap: wrap; gap: 8px 24px; background: #fff; border: 1px solid #d5dbe1;
            border-radius: 8px; padding: 12px 16px; font-size: 14px; }
  .tag { display: inline-block; padding: 2px 10px; border-radius: 12px; font-weight: 700;
         background: {{ '#7a1f2b' if sale else '#12355b' }}; color: #fff; }
  table { width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #d5dbe1; margin-top: 20px; }
  th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid #e6eaee; }
  th { background: #eef2f6; font-size: 14px; }
  .old { text-decoration: line-through; color: #6b7680; margin-right: 6px; }
  .new { color: #7a1f2b; font-weight: 700; }
  footer { max-width: 900px; margin: 32px auto; padding: 0 16px; font-size: 13px; color: #5b6773; }
</style></head>
<body>
<header>
  <h1>NorthCo Retailers Inventory</h1>
  <p>Student ID: <strong>{{ student_id }}</strong></p>
</header>
{% if sale %}<div class="banner">Holiday Sale: {{ pct }}% off everything</div>{% endif %}
<main>
  <div class="status">
    <span>Version: <span class="tag">{{ version }}</span></span>
    <span>Container app: <strong>{{ app_name }}</strong></span>
    <span>Revision: <strong>{{ revision }}</strong></span>
    <span>Replica: <strong>{{ replica }}</strong></span>
  </div>
  <table>
    <tr><th>Product</th><th>Description</th><th>Price</th></tr>
    {% for p in products %}
    <tr>
      <td><strong>{{ p.name }}</strong></td>
      <td>{{ p.desc }}</td>
      <td>{% if sale %}<span class="old">${{ "%.2f"|format(p.price) }}</span><span class="new">${{ "%.2f"|format(p.price * (100 - pct) / 100) }}</span>{% else %}${{ "%.2f"|format(p.price) }}{% endif %}</td>
    </tr>
    {% endfor %}
  </table>
</main>
<footer>Served from a container. Health check: <a href="/health">/health</a></footer>
</body></html>"""


@app.get("/")
def index():
    return render_template_string(
        PAGE, products=PRODUCTS, sale=APP_VERSION == "v2", pct=SALE_PERCENT,
        version=APP_VERSION, student_id=STUDENT_ID, app_name=APP_NAME,
        revision=REVISION, replica=REPLICA)


@app.get("/health")
def health():
    return jsonify(status="ok", version=APP_VERSION, student_id=STUDENT_ID,
                   container_app=APP_NAME, revision=REVISION, replica=REPLICA)
