# LuminaLED - Modern LED Lighting Company Website

A professional, responsive Flask-based website for an LED lighting company with complete product management and admin panel.

## Features

### Public Website
- **Hero Section**: Rotating banner carousel with 3 slides showcasing key value propositions
- **Product Categories**: LED Panels, Bulbs & Spots, Cylinders & Track, Flood & Street
- **Product Listings**: Filterable product catalog with category-based navigation
- **Product Details**: Comprehensive product pages with specifications, features, and image galleries
- **Product Compare**: Skeleton functionality for comparing up to 4 products
- **About Page**: Company story, mission, values, and advantages
- **Services Page**: Detailed service offerings with process overview
- **Contact Page**: Contact form with business information and embedded map
- **FAQ Accordion**: Interactive frequently asked questions section
- **Testimonial Carousel**: Customer testimonials with rotating display
- **Newsletter Signup**: Email subscription in footer
- **WhatsApp Widget**: Fixed floating button for instant messaging
- **Responsive Design**: Mobile-first design with Tailwind CSS
- **Color Scheme**: Dark navy (#0a1628) with orange accent (#ff6b35)

### Admin Panel
- **Dashboard**: Overview statistics and quick actions
- **Product Management**: Add, edit, delete products with full CRUD operations
- **Blog Management**: Create and manage blog posts
- **Category System**: Pre-configured product categories
- **JSON-based Storage**: Flexible storage for specifications, features, and galleries
- **Authentication**: Simple admin login (username: admin, password: admin123)

## Tech Stack

- **Backend**: Python 3.x with Flask
- **Database**: SQLite (easy to setup, no external dependencies)
- **ORM**: Flask-SQLAlchemy
- **Frontend**: Tailwind CSS (via CDN)
- **Icons**: Font Awesome 6
- **JavaScript**: Vanilla JS for interactivity

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Initialize Database and Run

```bash
python app.py
```

This will:
1. Create the SQLite database (`led_lighting.db`)
2. Initialize default categories
3. Create sample products and testimonials
4. Start the development server at `http://127.0.0.1:5000`

### Step 3: Access the Website

**Public Website**: http://127.0.0.1:5000

**Admin Panel**: http://127.0.0.1:5000/admin/login
- Username: `admin`
- Password: `admin123`

## Project Structure

```
project/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── led_lighting.db                 # SQLite database (created on first run)
├── templates/                      # Jinja2 templates
│   ├── base.html                   # Base layout with navigation
│   ├── index.html                  # Homepage with hero & features
│   ├── about.html                  # About us page
│   ├── services.html               # Services page
│   ├── products.html               # Product listing page
│   ├── product_detail.html         # Single product page
│   ├── contact.html                # Contact form page
│   └── admin/                      # Admin panel templates
│       ├── base.html               # Admin base layout
│       ├── login.html              # Admin login
│       ├── dashboard.html          # Admin dashboard
│       ├── products.html           # Product list (admin)
│       ├── product_form.html       # Add/edit product
│       ├── blog.html               # Blog post list (admin)
│       └── blog_form.html          # Add/edit blog post
└── static/                         # Static assets (created automatically)
    ├── css/
    ├── js/
    └── images/
```

## Database Schema

### Tables

1. **categories**: Product categories (LED Panels, Bulbs, etc.)
2. **products**: LED products with specifications and features
3. **blog_posts**: Blog articles and updates
4. **testimonials**: Customer testimonials
5. **newsletter_subscribers**: Email subscribers

## Adding Products

### Via Admin Panel
1. Login to admin panel
2. Navigate to Products → Add New Product
3. Fill in product details:
   - Name and slug (URL-friendly identifier)
   - Category selection
   - Price
   - Descriptions (short and full)
   - Image URL (use Pexels for stock photos)
   - Gallery images (JSON array): `["url1", "url2"]`
   - Specifications (JSON object): `{"Wattage": "40W", "Lumens": "4000lm"}`
   - Features (JSON array): `["Energy Efficient", "Glare-Free"]`
4. Set as featured and/or active
5. Save product

### JSON Format Examples

**Gallery Images:**
```json
[
  "https://images.pexels.com/photos/1112598/pexels-photo-1112598.jpeg",
  "https://images.pexels.com/photos/1457847/pexels-photo-1457847.jpeg"
]
```

**Specifications:**
```json
{
  "Wattage": "40W",
  "Lumens": "4000lm",
  "Color Temperature": "4000K",
  "Dimensions": "600x600mm",
  "Lifespan": "50,000 hours"
}
```

**Features:**
```json
[
  "Energy Efficient",
  "Glare-Free",
  "Long Lifespan",
  "3-Year Warranty",
  "Easy Installation"
]
```

## Customization

### Changing Admin Credentials
Edit `app.py` line in `admin_login()` route:
```python
if username == 'your_username' and password == 'your_password':
```

### Changing Colors
The color scheme is defined in Tailwind config in base templates:
- Navy: `#0a1628` (primary dark)
- Orange: `#ff6b35` (accent color)

### Adding New Categories
Use Flask shell or admin interface to add categories:
```python
from app import app, db, Category
with app.app_context():
    category = Category(name='New Category', slug='new-category', description='Description')
    db.session.add(category)
    db.session.commit()
```

### Using Stock Images
All product images use Pexels URLs. When adding products, search for LED lighting images on:
- https://www.pexels.com/search/led%20lighting/

## Features to Implement

The following features have skeleton implementations and can be expanded:

1. **Product Comparison**: Compare functionality exists but needs backend logic
2. **PDF Catalog Download**: Button exists but needs PDF generation
3. **Blog Public Pages**: Blog posts can be created but no public display pages yet
4. **Search Functionality**: Can be added to product listings
5. **User Reviews**: Database ready but UI not implemented
6. **Advanced Filters**: Category filter exists, can add price/rating filters

## Production Deployment

### Security Considerations
1. Change `SECRET_KEY` in `app.py`
2. Update admin credentials
3. Use environment variables for sensitive data
4. Use PostgreSQL or MySQL instead of SQLite
5. Enable HTTPS
6. Set `debug=False` in production

### Recommended Changes for Production
```python
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'fallback-secret-key')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///led_lighting.db')
```

## Support & Documentation

### Flask Documentation
- https://flask.palletsprojects.com/

### Tailwind CSS
- https://tailwindcss.com/docs

### Font Awesome Icons
- https://fontawesome.com/icons

## License

This project is provided as-is for commercial use.

## Credits

- Stock images from Pexels (https://www.pexels.com)
- Icons by Font Awesome
- CSS framework by Tailwind CSS
