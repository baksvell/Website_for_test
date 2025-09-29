from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, TextAreaField, SelectField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError
from datetime import datetime
import os
import secrets

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(16)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_website.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Модели базы данных
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<User {self.username}>'

class ContactMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_read = db.Column(db.Boolean, default=False)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    in_stock = db.Column(db.Boolean, default=True)
    stock_quantity = db.Column(db.Integer, default=0)

# Формы
class RegistrationForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[DataRequired(), Length(min=3, max=20)])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Пароль', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Подтвердите пароль', validators=[DataRequired(), EqualTo('password')])
    agree_terms = BooleanField('Согласен с условиями', validators=[DataRequired()])
    submit = SubmitField('Зарегистрироваться')
    
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Это имя пользователя уже занято')
    
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('Этот email уже зарегистрирован')

class LoginForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    remember_me = BooleanField('Запомнить меня')
    submit = SubmitField('Войти')

class ContactForm(FlaskForm):
    name = StringField('Имя', validators=[DataRequired(), Length(min=2, max=50)])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    subject = SelectField('Тема', choices=[
        ('general', 'Общие вопросы'),
        ('support', 'Техническая поддержка'),
        ('bug', 'Сообщить об ошибке'),
        ('feature', 'Предложение функции'),
        ('other', 'Другое')
    ], validators=[DataRequired()])
    message = TextAreaField('Сообщение', validators=[DataRequired(), Length(min=10, max=1000)])
    submit = SubmitField('Отправить')

class SearchForm(FlaskForm):
    query = StringField('Поиск', validators=[DataRequired()])
    category = SelectField('Категория', choices=[
        ('all', 'Все категории'),
        ('electronics', 'Электроника'),
        ('books', 'Книги'),
        ('clothing', 'Одежда'),
        ('home', 'Дом и сад')
    ])
    submit = SubmitField('Найти')

# Маршруты
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data,
            password=form.password.data  # В реальном приложении нужно хешировать пароль
        )
        db.session.add(user)
        db.session.commit()
        flash('Регистрация прошла успешно!', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.password == form.password.data:  # В реальном приложении нужно проверять хеш
            session['user_id'] = user.id
            session['username'] = user.username
            flash('Вы успешно вошли в систему!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Неверное имя пользователя или пароль', 'error')
    return render_template('login.html', form=form)

@app.route('/logout')
def logout():
    session.clear()
    flash('Вы вышли из системы', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Пожалуйста, войдите в систему', 'error')
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    return render_template('dashboard.html', user=user)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        message = ContactMessage(
            name=form.name.data,
            email=form.email.data,
            subject=form.subject.data,
            message=form.message.data
        )
        db.session.add(message)
        db.session.commit()
        flash('Ваше сообщение отправлено!', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html', form=form)

@app.route('/products')
def products():
    category = request.args.get('category', 'all')
    search_query = request.args.get('search', '')
    
    query = Product.query
    
    if category != 'all':
        query = query.filter_by(category=category)
    
    if search_query:
        query = query.filter(Product.name.contains(search_query))
    
    products = query.all()
    return render_template('products.html', products=products, current_category=category)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    return render_template('product_detail.html', product=product)

@app.route('/api/products')
def api_products():
    products = Product.query.all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'price': p.price,
        'category': p.category,
        'in_stock': p.in_stock
    } for p in products])

@app.route('/test-scenarios')
def test_scenarios():
    return render_template('test_scenarios.html')

@app.route('/test-scenarios/forms')
def test_forms():
    return render_template('test_forms.html')

@app.route('/test-scenarios/validation')
def test_validation():
    return render_template('test_validation.html')

@app.route('/test-scenarios/ajax')
def test_ajax():
    return render_template('test_ajax.html')

@app.route('/test-scenarios/errors')
def test_errors():
    error_type = request.args.get('type', '404')
    if error_type == '404':
        return render_template('404.html'), 404
    elif error_type == '500':
        return render_template('500.html'), 500
    elif error_type == '403':
        return render_template('403.html'), 403
    return redirect(url_for('test_scenarios'))

@app.route('/api/test-data')
def api_test_data():
    return jsonify({
        'users': User.query.count(),
        'messages': ContactMessage.query.count(),
        'products': Product.query.count(),
        'timestamp': datetime.utcnow().isoformat()
    })

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Добавляем тестовые данные
        if Product.query.count() == 0:
            test_products = [
                Product(name='Смартфон', description='Современный смартфон', price=25000, category='electronics', stock_quantity=10),
                Product(name='Ноутбук', description='Игровой ноутбук', price=75000, category='electronics', stock_quantity=5),
                Product(name='Книга Python', description='Учебник по Python', price=1500, category='books', stock_quantity=20),
                Product(name='Футболка', description='Хлопковая футболка', price=800, category='clothing', stock_quantity=50),
                Product(name='Горшок для цветов', description='Керамический горшок', price=300, category='home', stock_quantity=15),
            ]
            for product in test_products:
                db.session.add(product)
            db.session.commit()
    
    app.run(debug=True)
