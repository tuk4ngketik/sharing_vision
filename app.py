from flask import Flask, jsonify , request, render_template 
from flask_sqlalchemy import SQLAlchemy 
from sqlalchemy.sql import func 
from flask_migrate import Migrate
import datetime

from artikel_form import ArtikelForm 

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sharing-vision' 
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:@localhost/sharing_vision_test'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False 
db = SQLAlchemy(app)
migrate = Migrate(app, db) 
class Posts(db.Model): 
    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(80), nullable=False)
    title = db.Column(db.String(200),   nullable=False)
    content = db.Column(db.Text,   nullable=False)
    status = db.Column(db.String(20),   nullable=False)
    created_date = db.Column(db.DateTime,   nullable=False)
    updated_date = db.Column(db.DateTime, onupdate=func.now()) 
    def __repr__(self):
        return f'<Posts {self.title}>' 

@app.route('/')
def home(): 
    return preview() 

@app.route('/article', methods=['GET', 'POST'])
@app.route('/article/<int:post_id>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def article( post_id = None ): 
    if request.method == 'GET': 
        if post_id == None :
            status = request.args.get('status')
            return all(status)
        else:
            return detail(post_id) 
    if request.method == 'POST':
        return insert() 
    if request.method == 'PUT':
        return update(post_id) 
    if request.method == 'DELETE':
        return hapus(post_id) 

@app.route('/preview', methods=['GET'])
def preview(): 
    page = request.args.get('page', 1, type=int)
    per_page = 3
    artikel_paginasi = db.paginate(db.select(Posts).order_by(Posts.id), page=page, per_page=per_page) 
    return render_template('preview.html', artikel_paginasi=artikel_paginasi) 
 
@app.route('/edit', methods=['GET'])
@app.route('/edit/<int:post_id>', methods=['GET'])
def edit(post_id = None ): 
    form = ArtikelForm() 
    artikel = db.session.get(Posts, post_id) 
    return render_template('edit.html', form=form, artikel=artikel )

@app.route('/trash/<int:post_id>', methods=['GET'])
def trash(post_id = None ): 
    form = ArtikelForm() 
    artikel = db.session.get(Posts, post_id) 
    return render_template('trash.html', form=form, artikel=artikel )

@app.route('/add')
def add(): 
    form = ArtikelForm() 
    return render_template('add.html', form=form )

def all(status):   
    print('All Posts filter by status') 
    if(status == None  or status == '' ):
        status ='publish'
    query = db.select(Posts).filter_by(status=status) 
    status_articles = db.session.execute(query).scalars().all()  
    return render_template('all.html', status_articles=status_articles, status=status) 
def detail(post_id):
    print('Detail')  
    article = db.session.get(Posts, post_id) 
    if article:
        return render_template('detail.html', post=article)
    else:
        return "Artikel tidak ditemukan!", 404



def insert():
    print('Handle Action insert')
    form = ArtikelForm() 
    if form.validate_on_submit(): 
        new_post = Posts( 
            category = request.form.get('category'),
            title = request.form.get('title'),
            content = request.form.get('content'),
            status = request.form.get('status'),
            created_date = datetime.datetime.now(),
            updated_date = datetime.datetime.now()
        ) 
        db.session.add(new_post)
        db.session.commit()
        return ret_json(True, 'Artikel Berhasil ditambah', [] )  
    return ret_json(False, 'Errors', form.errors )

def update(id):
    print('Handle Action PUT')
    form = ArtikelForm()  
    article = db.session.get(Posts, id) 
    if form.validate_on_submit():  
        article.title = request.form.get('title')
        article.content = request.form.get('content')
        article.category = request.form.get('category') 
        article.status = request.form.get('status') 
        db.session.add(article)
        db.session.commit()
        return ret_json(True, 'Artikel Berhasil diperbaharui', [] )   
    return ret_json(False, 'Errors', form.errors )
 
def hapus(id):
    print('Delete Posts') 
    article = db.session.get(Posts, id)  
    article.status = 'trash'
    db.session.add(article)
    db.session.commit()
    return ret_json(True, 'Artikel Berhasil dihapus', [] )   


def ret_json(status, message, data): 
    data_json = {
            'status': status, 
            'msg' : message, 
            'data' : data
    } 
    return jsonify(data_json)

if __name__ == '__main__':
    app.run(debug=True)