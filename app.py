from flask import Flask, render_template, request, redirect
import mysql.connector
from flask import Flask, render_template, request, redirect
import os
from urllib.parse import urlparse

app = Flask(__name__)

# ✅ Correct environment variable
db_url = os.getenv("DATABASE_URL")

# 👉 fallback (only for testing)
if not db_url:
    db_url = "mysql://root:LgAPRwRZhTpUsUtThciQrijoVhhYOZQQ@centerbeam.proxy.rlwy.net:57107/railway"

# ✅ Parse URL
url = urlparse(db_url)

# ✅ Proper DB connection (ONLY ONCE)
db = mysql.connector.connect(
    host=url.hostname,
    user=url.username,
    password=url.password,
    database=url.path[1:],  # remove "/"
    port=url.port
)

cursor = db.cursor()

# HOME PAGE
@app.route('/')
def home():
    cursor.execute("SELECT * FROM customer")
    data = cursor.fetchall()
    return render_template('home.html', customers=data)

# ADD PAGE
@app.route('/add_page')
def add_page():
    return render_template('add.html')

# INSERT
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    mobile = request.form['mobile']
    amount = request.form['amount']
    location = request.form['location']

    cursor.execute(
        "INSERT INTO customer VALUES (%s,%s,%s,%s)",
        (name, mobile, amount, location)
    )
    db.commit()
    return redirect('/')

# DELETE
@app.route('/delete/<mobile>')
def delete(mobile):
    cursor.execute("DELETE FROM customer WHERE mobile=%s", (mobile,))
    db.commit()
    return redirect('/')

# EDIT PAGE
@app.route('/edit/<mobile>')
def edit(mobile):
    cursor.execute("SELECT * FROM customer WHERE mobile=%s", (mobile,))
    data = cursor.fetchone()
    return render_template('edit.html', customer=data)

# UPDATE
@app.route('/update', methods=['POST'])
def update():
    name = request.form['name']
    mobile = request.form['mobile']
    amount = request.form['amount']
    location = request.form['location']

    cursor.execute(
        "UPDATE customer SET name=%s, amount=%s, location=%s WHERE mobile=%s",
        (name, amount, location, mobile)
    )
    db.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)

