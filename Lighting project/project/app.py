from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from functools import wraps
import os
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///led_lighting.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Models
class Category(db.Model):
    __tablename__ = 'categories'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    slug = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text, default='')
    image_url = db.Column(db.String(500), default='')
    display_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    products = db.relationship('Product', backref='category', lazy=True)

class Product(db.Model):
    __tablename__ = 'products'
    id = db.Column(db.Integer, primary_key=True)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=True)
    name = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), unique=True, nullable=False)
    short_description = db.Column(db.Text, default='')
    full_description = db.Column(db.Text, default='')
    image_url = db.Column(db.String(500), default='')
    gallery_images = db.Column(db.Text, default='[]')
    specifications = db.Column(db.Text, default='{}')
    features = db.Column(db.Text, default='[]')
    price = db.Column(db.Float, default=0.0)
    is_featured = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    @property
    def gallery_images_list(self):
        try:
            return json.loads(self.gallery_images) if self.gallery_images else []
        except:
            return []

    @property
    def specifications_dict(self):
        try:
            return json.loads(self.specifications) if self.specifications else {}
        except:
            return {}

    @property
    def features_list(self):
        try:
            return json.loads(self.features) if self.features else []
        except:
            return []

class BlogPost(db.Model):
    __tablename__ = 'blog_posts'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    slug = db.Column(db.String(300), unique=True, nullable=False)
    excerpt = db.Column(db.Text, default='')
    content = db.Column(db.Text, default='')
    image_url = db.Column(db.String(500), default='')
    author = db.Column(db.String(100), default='Admin')
    is_published = db.Column(db.Boolean, default=False)
    published_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Testimonial(db.Model):
    __tablename__ = 'testimonials'
    id = db.Column(db.Integer, primary_key=True)
    client_name = db.Column(db.String(100), nullable=False)
    client_company = db.Column(db.String(200), default='')
    client_image = db.Column(db.String(500), default='')
    testimonial_text = db.Column(db.Text, nullable=False)
    rating = db.Column(db.Integer, default=5)
    is_active = db.Column(db.Boolean, default=True)
    display_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class NewsletterSubscriber(db.Model):
    __tablename__ = 'newsletter_subscribers'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(200), unique=True, nullable=False)
    subscribed_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

# Admin authentication decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('admin_logged_in'):
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

# Public Routes
@app.route('/')
def index():
    featured_products = Product.query.filter_by(is_featured=True, is_active=True).limit(6).all()
    categories = Category.query.order_by(Category.display_order).all()
    testimonials = Testimonial.query.filter_by(is_active=True).order_by(Testimonial.display_order).limit(6).all()
    return render_template('index.html',
                         featured_products=featured_products,
                         categories=categories,
                         testimonials=testimonials)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/products')
def products():
    category_slug = request.args.get('category')
    if category_slug:
        category = Category.query.filter_by(slug=category_slug).first()
        products_list = Product.query.filter_by(category_id=category.id, is_active=True).all() if category else []
    else:
        category = None
        products_list = Product.query.filter_by(is_active=True).all()

    categories = Category.query.order_by(Category.display_order).all()
    return render_template('products.html',
                         products=products_list,
                         categories=categories,
                         selected_category=category)

@app.route('/product/<slug>')
def product_detail(slug):
    product = Product.query.filter_by(slug=slug, is_active=True).first_or_404()
    related_products = Product.query.filter(
        Product.category_id == product.category_id,
        Product.id != product.id,
        Product.is_active == True
    ).limit(4).all()
    return render_template('product_detail.html',
                         product=product,
                         related_products=related_products)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        flash('Thank you for your message! We will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html')

@app.route('/api/newsletter/subscribe', methods=['POST'])
def newsletter_subscribe():
    data = request.get_json()
    email = data.get('email')

    if not email:
        return jsonify({'success': False, 'message': 'Email is required'}), 400

    existing = NewsletterSubscriber.query.filter_by(email=email).first()
    if existing:
        return jsonify({'success': False, 'message': 'Email already subscribed'}), 400

    subscriber = NewsletterSubscriber(email=email)
    db.session.add(subscriber)
    db.session.commit()

    return jsonify({'success': True, 'message': 'Successfully subscribed to newsletter!'})

# Admin Routes
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == 'admin' and password == 'admin123':
            session['admin_logged_in'] = True
            flash('Successfully logged in!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid credentials', 'error')

    return render_template('admin/login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    flash('Successfully logged out', 'success')
    return redirect(url_for('index'))

@app.route('/admin')
@admin_required
def admin_dashboard():
    products_count = Product.query.count()
    categories_count = Category.query.count()
    blog_posts_count = BlogPost.query.count()
    subscribers_count = NewsletterSubscriber.query.count()

    return render_template('admin/dashboard.html',
                         products_count=products_count,
                         categories_count=categories_count,
                         blog_posts_count=blog_posts_count,
                         subscribers_count=subscribers_count)

@app.route('/admin/products')
@admin_required
def admin_products():
    products = Product.query.order_by(Product.created_at.desc()).all()
    return render_template('admin/products.html', products=products)

@app.route('/admin/products/add', methods=['GET', 'POST'])
@admin_required
def admin_products_add():
    if request.method == 'POST':
        product = Product(
            name=request.form.get('name'),
            slug=request.form.get('slug'),
            category_id=request.form.get('category_id') or None,
            short_description=request.form.get('short_description', ''),
            full_description=request.form.get('full_description', ''),
            image_url=request.form.get('image_url', ''),
            gallery_images=request.form.get('gallery_images', '[]'),
            specifications=request.form.get('specifications', '{}'),
            features=request.form.get('features', '[]'),
            price=float(request.form.get('price', 0)),
            is_featured=bool(request.form.get('is_featured')),
            is_active=bool(request.form.get('is_active', True))
        )
        db.session.add(product)
        db.session.commit()
        flash('Product added successfully!', 'success')
        return redirect(url_for('admin_products'))

    categories = Category.query.all()
    return render_template('admin/product_form.html', product=None, categories=categories)

@app.route('/admin/products/edit/<int:id>', methods=['GET', 'POST'])
@admin_required
def admin_products_edit(id):
    product = Product.query.get_or_404(id)

    if request.method == 'POST':
        product.name = request.form.get('name')
        product.slug = request.form.get('slug')
        product.category_id = request.form.get('category_id') or None
        product.short_description = request.form.get('short_description', '')
        product.full_description = request.form.get('full_description', '')
        product.image_url = request.form.get('image_url', '')
        product.gallery_images = request.form.get('gallery_images', '[]')
        product.specifications = request.form.get('specifications', '{}')
        product.features = request.form.get('features', '[]')
        product.price = float(request.form.get('price', 0))
        product.is_featured = bool(request.form.get('is_featured'))
        product.is_active = bool(request.form.get('is_active'))
        product.updated_at = datetime.utcnow()

        db.session.commit()
        flash('Product updated successfully!', 'success')
        return redirect(url_for('admin_products'))

    categories = Category.query.all()
    return render_template('admin/product_form.html', product=product, categories=categories)

@app.route('/admin/products/delete/<int:id>', methods=['POST'])
@admin_required
def admin_products_delete(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    flash('Product deleted successfully!', 'success')
    return redirect(url_for('admin_products'))

@app.route('/admin/blog')
@admin_required
def admin_blog():
    posts = BlogPost.query.order_by(BlogPost.created_at.desc()).all()
    return render_template('admin/blog.html', posts=posts)

@app.route('/admin/blog/add', methods=['GET', 'POST'])
@admin_required
def admin_blog_add():
    if request.method == 'POST':
        post = BlogPost(
            title=request.form.get('title'),
            slug=request.form.get('slug'),
            excerpt=request.form.get('excerpt', ''),
            content=request.form.get('content', ''),
            image_url=request.form.get('image_url', ''),
            author=request.form.get('author', 'Admin'),
            is_published=bool(request.form.get('is_published')),
            published_at=datetime.utcnow() if request.form.get('is_published') else None
        )
        db.session.add(post)
        db.session.commit()
        flash('Blog post added successfully!', 'success')
        return redirect(url_for('admin_blog'))

    return render_template('admin/blog_form.html', post=None)

@app.route('/admin/blog/edit/<int:id>', methods=['GET', 'POST'])
@admin_required
def admin_blog_edit(id):
    post = BlogPost.query.get_or_404(id)

    if request.method == 'POST':
        post.title = request.form.get('title')
        post.slug = request.form.get('slug')
        post.excerpt = request.form.get('excerpt', '')
        post.content = request.form.get('content', '')
        post.image_url = request.form.get('image_url', '')
        post.author = request.form.get('author', 'Admin')
        post.is_published = bool(request.form.get('is_published'))
        if post.is_published and not post.published_at:
            post.published_at = datetime.utcnow()
        post.updated_at = datetime.utcnow()

        db.session.commit()
        flash('Blog post updated successfully!', 'success')
        return redirect(url_for('admin_blog'))

    return render_template('admin/blog_form.html', post=post)

@app.route('/admin/blog/delete/<int:id>', methods=['POST'])
@admin_required
def admin_blog_delete(id):
    post = BlogPost.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()
    flash('Blog post deleted successfully!', 'success')
    return redirect(url_for('admin_blog'))

def init_db():
    with app.app_context():
        db.create_all()

        # Create default categories if none exist
        if Category.query.count() == 0:
            categories_data = [
                {'name': 'LED Panels', 'slug': 'led-panels', 'description': 'Energy-efficient LED panel lights for modern spaces', 'display_order': 1},
                {'name': 'Bulbs & Spots', 'slug': 'bulbs-spots', 'description': 'LED bulbs and spotlights for every need', 'display_order': 2},
                {'name': 'Cylinders & Track', 'slug': 'cylinders-track', 'description': 'Cylindrical and track lighting solutions', 'display_order': 3},
                {'name': 'Flood & Street', 'slug': 'flood-street', 'description': 'High-power LED flood and street lights', 'display_order': 4}
            ]
            for cat_data in categories_data:
                category = Category(**cat_data)
                db.session.add(category)
            db.session.commit()
            print("Default categories created!")

        # Create sample products if none exist
        if Product.query.count() == 0:
            category = Category.query.first()
            sample_products = [
                {
                    'name': 'Ultra-Slim LED Panel 600x600',
                    'slug': 'ultra-slim-led-panel-600x600',
                    'category_id': category.id if category else None,
                    'short_description': 'High-efficiency 40W LED panel with uniform light distribution',
                    'full_description': 'Our ultra-slim LED panel provides exceptional brightness and energy savings for commercial and residential applications.',
                    'image_url': 'https://images.pexels.com/photos/1112598/pexels-photo-1112598.jpeg?auto=compress&cs=tinysrgb&w=600',
                    'specifications': json.dumps({'Wattage': '40W', 'Lumens': '4000lm', 'Color Temperature': '4000K', 'Dimensions': '600x600mm'}),
                    'features': json.dumps(['Energy Efficient', 'Glare-Free', 'Long Lifespan', '3-Year Warranty']),
                    'price': 49.99,
                    'is_featured': True,
                    'is_active': True
                }
            ]
            for prod_data in sample_products:
                product = Product(**prod_data)
                db.session.add(product)
            db.session.commit()
            print("Sample products created!")

        # Create sample testimonial if none exist
        if Testimonial.query.count() == 0:
            testimonial = Testimonial(
                client_name='John Smith',
                client_company='Tech Solutions Inc.',
                testimonial_text='Exceptional quality and service. The LED panels transformed our office space with better lighting and lower energy costs.',
                rating=5,
                is_active=True,
                display_order=1
            )
            db.session.add(testimonial)
            db.session.commit()
            print("Sample testimonial created!")

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
