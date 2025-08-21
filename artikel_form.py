from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, validators

class ArtikelForm(FlaskForm):
    category = StringField('Kategori', [validators.DataRequired(), validators.Length(min=3, max=25)])
    title = StringField('Judul', [validators.DataRequired(), validators.Length(min=20, max=100)])
    content = StringField('Teks', [validators.DataRequired(), validators.Length(min=200 )])
    status = StringField('Status', [validators.DataRequired() ] )