from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length
from datetime import datetime
import os

# Configuração da aplicação Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = 'sua-chave-secreta-aqui'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicialização do banco de dados
db = SQLAlchemy(app)

# Modelo de Post para o banco de dados
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(100), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"Post('{self.title}', '{self.author}')"

# Formulário WTForms para criar posts
class PostForm(FlaskForm):
    title = StringField('Título', validators=[DataRequired(), Length(min=2, max=200)])
    content = TextAreaField('Conteúdo', validators=[DataRequired(), Length(min=10)])
    author = StringField('Autor', validators=[DataRequired(), Length(min=2, max=100)])
    submit = SubmitField('Publicar')

# Formulário de busca
class SearchForm(FlaskForm):
    search = StringField('Buscar', validators=[DataRequired()])
    submit = SubmitField('🔍')

# Rota principal - lista todos os posts
@app.route('/')
def index():
    search_form = SearchForm()
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    
    if search:
        posts = Post.query.filter(
            Post.title.contains(search) | 
            Post.content.contains(search) |
            Post.author.contains(search)
        ).order_by(Post.date_created.desc()).paginate(page=page, per_page=5)
    else:
        posts = Post.query.order_by(Post.date_created.desc()).paginate(page=page, per_page=5)
    
    return render_template('index.html', posts=posts, search_form=search_form, search=search)

# Rota para criar novo post
@app.route('/post/new', methods=['GET', 'POST'])
def new_post():
    form = PostForm()
    
    if form.validate_on_submit():
        post = Post(
            title=form.title.data,
            content=form.content.data,
            author=form.author.data
        )
        db.session.add(post)
        db.session.commit()
        flash('Post criado com sucesso!', 'success')
        return redirect(url_for('index'))
    
    return render_template('create_post.html', form=form, title='Novo Post')

# Rota para ver um post específico
@app.route('/post/<int:post_id>')
def post(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('post.html', post=post)

# Rota para editar um post
@app.route('/post/<int:post_id>/edit', methods=['GET', 'POST'])
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)
    form = PostForm()
    
    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        post.author = form.author.data
        db.session.commit()
        flash('Post atualizado com sucesso!', 'success')
        return redirect(url_for('post', post_id=post.id))
    
    elif request.method == 'GET':
        form.title.data = post.title
        form.content.data = post.content
        form.author.data = post.author
    
    return render_template('create_post.html', form=form, title='Editar Post')

# Rota para deletar um post
@app.route('/post/<int:post_id>/delete', methods=['POST'])
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    flash('Post deletado com sucesso!', 'success')
    return redirect(url_for('index'))

# Rota sobre o blog
@app.route('/about')
def about():
    return render_template('about.html', title='Sobre')

# Handler para erro 404
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

# Handler para erro 500
@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

# Inicialização do banco de dados
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)
