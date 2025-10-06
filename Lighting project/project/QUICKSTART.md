# Quick Start Guide

## Installation (3 Easy Steps)

### Step 1: Install Python
Make sure Python 3.8 or higher is installed on your system.

**Check if Python is installed:**
```bash
python3 --version
# or
python --version
```

**If not installed, download from:**
- Windows/Mac: https://www.python.org/downloads/
- Linux: Use your package manager (e.g., `sudo apt install python3 python3-pip`)

### Step 2: Install Dependencies
Navigate to the project folder and run:

**Linux/Mac:**
```bash
python3 -m pip install -r requirements.txt
```

**Windows:**
```bash
python -m pip install -r requirements.txt
```

### Step 3: Run the Application

**Easy Method - Use the run scripts:**

Linux/Mac:
```bash
./run.sh
```

Windows:
```bash
run.bat
```

**Manual Method:**
```bash
python3 app.py
# or on Windows
python app.py
```

The application will:
1. Create the database
2. Set up default categories
3. Add sample products
4. Start the server at http://127.0.0.1:5000

## Access the Website

### Public Website
Open your browser and go to:
```
http://127.0.0.1:5000
```

### Admin Panel
```
http://127.0.0.1:5000/admin/login

Username: admin
Password: admin123
```

## What You'll See

### Homepage Features
- Rotating hero banner with 3 slides
- Statistics showcase (80% savings, 50,000 hour lifespan)
- Why Choose LED section
- Product categories grid
- Featured products
- Customer testimonials carousel
- FAQ accordion
- Newsletter signup

### Product Pages
- Category filtering
- Product cards with images and prices
- Product comparison feature (up to 4 products)
- Detailed product pages with specifications

### Admin Panel
- Dashboard with statistics
- Product management (add/edit/delete)
- Blog post management
- Simple authentication

## Adding Your First Product

1. Login to admin panel
2. Click "Products" in sidebar
3. Click "Add New Product"
4. Fill in:
   - Product name: "LED Panel 600x600"
   - Slug: "led-panel-600x600"
   - Category: Choose one
   - Price: 49.99
   - Short description: Brief product overview
   - Full description: Detailed information
   - Image URL: Get from https://www.pexels.com/search/led/
   - Specifications: `{"Wattage": "40W", "Lumens": "4000lm"}`
   - Features: `["Energy Efficient", "Long Lifespan"]`
   - Check "Active/Published"
5. Click "Save Product"

## Finding Stock Images

Use Pexels for high-quality LED lighting images:
1. Go to https://www.pexels.com
2. Search for "LED lighting", "LED panel", "LED bulb", etc.
3. Right-click on image → Copy image address
4. Paste URL in "Image URL" field

## Troubleshooting

### Port Already in Use
If port 5000 is busy, edit `app.py` and change the last line:
```python
app.run(debug=True, port=5001)  # Changed from 5000
```

### Database Locked
If you see database locked errors:
1. Stop the server (Ctrl+C)
2. Delete `led_lighting.db`
3. Restart the server

### Module Not Found
Make sure all dependencies are installed:
```bash
python3 -m pip install Flask Flask-SQLAlchemy
```

### Can't Access from Other Devices
To access from other computers on your network, change the last line in `app.py`:
```python
app.run(debug=True, host='0.0.0.0')
```
Then access using your computer's IP address: `http://192.168.x.x:5000`

## Next Steps

1. **Customize Colors**: Edit the Tailwind config in templates to change colors
2. **Add Products**: Use admin panel to add your LED products
3. **Update Contact Info**: Edit `templates/contact.html` with your details
4. **Change Admin Password**: Edit login credentials in `app.py`
5. **Add WhatsApp Number**: Edit the WhatsApp link in `templates/base.html`
6. **Add Blog Posts**: Use admin panel to publish articles

## Production Deployment

When ready to deploy to production:

1. Change secret key in `app.py`
2. Update admin credentials
3. Switch to PostgreSQL/MySQL
4. Set `debug=False`
5. Use a production server (Gunicorn, uWSGI)
6. Enable HTTPS
7. Set up proper environment variables

## Support

For Flask documentation: https://flask.palletsprojects.com/
For Tailwind CSS: https://tailwindcss.com/docs
For Python help: https://www.python.org/doc/

Enjoy your new LED lighting website!
