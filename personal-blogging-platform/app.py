from flask import Flask, request,jsonify
import mysql.connector

app = Flask(__name__)

#Database connection...
def database():
    return mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = '5010',
        database = 'blogger'
    )
    
#This end point is to fetch all articles into the Home page..
@app.route('/articles', methods=['GET'])
def show():
    conn = database()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM ARTICLES")
    articles = cursor.fetchall()
    conn.close()
    return jsonify(articles),200

# To create new article..
@app.route('/create',methods=['POST'])
def create():
    data=request.get_json()
    id = data.get("id")
    title = data.get('title')
    content = data.get('content')
    
    if not title or not content:
        return jsonify({'error': 'Title and content are required'}), 400

    conn = database()
    cursor = conn.cursor()
    sql = "INSERT INTO ARTICLES (id,title,content) VALUES (%s,%s,%s)"
    cursor.execute(sql,(id,title,content))
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Article created successfully'}), 201

#To view a single article using its ID..
@app.route('/article/<string:title>',methods=['GET'])
def single_article(title):
    conn = database()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM ARTICLES WHERE title = %s", (title,))
    article = cursor.fetchone()
    conn.close()

    if article:
        return jsonify(article), 200
    return jsonify({'error': 'Article not found'}), 404
    
    
if __name__ == '__main__':
    app.run(debug = True)