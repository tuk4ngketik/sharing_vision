from flask import Flask, jsonify , request, render_template 
from artikel_form import ArtikelForm 

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sharing-vision'

@app.route('/')
def home(): 
    title_web = 'Sharing Vision' 
    return render_template('main.html', title_web=title_web)



@app.route('/article', methods=['GET', 'POST'])
def article(): 
    if request.method == 'GET':
        return render_template('all.html')
    if request.method == 'POST':
        return insert()


@app.route('/add')
def add(): 
    form = ArtikelForm() 
    return render_template('add.html', form=form )



def insert():
    print('Handle Action insert')
    form = ArtikelForm() 
    if form.validate_on_submit():
        data_artikel = {
            'category': form.title.data,
            'title': form.title.data,
            'content': form.content.data,
            'status': form.status.data
        }
        return ret_json(True, 'Artikel Berhasil ditambah', [] )  
    
    return ret_json(False, 'Errors', form.errors )   

def edit():
    print('edit')
    return ret_json(False, 'Errors', [] )

def hapus():
    print('Del')
    return ret_json(False, 'Errors', [] )


def ret_json(status, message, data): 
    data_json = {
            'status': status, 
            'msg' : message, 
            'data' : data
    } 
    return jsonify(data_json)

if __name__ == '__main__':
    app.run(debug=True)