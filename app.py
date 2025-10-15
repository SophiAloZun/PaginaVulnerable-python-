from flask import Flask, request, render_template_string, redirect, session, jsonify, make_response
import sqlite3
import os
import hashlib
from datetime import datetime

app = Flask(__name__)
# VULNERABILIDAD 1: Clave secreta débil y hardcodeada
app.secret_key = 'secreto123'

# Configuración de la base de datos
DB_NAME = 'vulnerable_app.db'

def init_db():
    """Inicializar la base de datos con datos de ejemplo"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Crear tablas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT,
            is_admin INTEGER DEFAULT 0
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT,
            price REAL,
            category TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY,
            product_id INTEGER,
            user_id INTEGER,
            comment TEXT,
            created_at TEXT
        )
    ''')
    
    # Insertar datos de ejemplo
    # VULNERABILIDAD 2: Contraseñas en texto plano
    cursor.execute("INSERT OR IGNORE INTO users (id, username, password, email, is_admin) VALUES (1, 'admin', 'admin123', 'admin@vulnerable.com', 1)")
    cursor.execute("INSERT OR IGNORE INTO users (id, username, password, email, is_admin) VALUES (2, 'usuario1', 'password', 'user1@vulnerable.com', 0)")
    cursor.execute("INSERT OR IGNORE INTO users (id, username, password, email, is_admin) VALUES (3, 'test', 'test123', 'test@vulnerable.com', 0)")
    
    cursor.execute("INSERT OR IGNORE INTO products (id, name, description, price, category) VALUES (1, 'Laptop Gaming', 'Laptop para juegos de alta gama', 1299.99, 'Electrónicos')")
    cursor.execute("INSERT OR IGNORE INTO products (id, name, description, price, category) VALUES (2, 'Smartphone', 'Teléfono inteligente último modelo', 699.99, 'Electrónicos')")
    cursor.execute("INSERT OR IGNORE INTO products (id, name, description, price, category) VALUES (3, 'Auriculares', 'Auriculares inalámbricos con cancelación de ruido', 199.99, 'Accesorios')")
    
    conn.commit()
    conn.close()

@app.route('/')
def home():
    """Página principal"""
    return render_template_string('''
    <!DOCTYPE html>
    <html>
    <head>
        <title>TiendaVulnerable.com - Inicio</title>
        <meta charset="UTF-8">
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            .header { text-align: center; color: #333; margin-bottom: 30px; }
            .nav { background: #007bff; padding: 15px; margin: -30px -30px 30px -30px; border-radius: 8px 8px 0 0; }
            .nav a { color: white; text-decoration: none; margin: 0 15px; font-weight: bold; }
            .nav a:hover { text-decoration: underline; }
            .feature { margin: 20px 0; padding: 15px; background: #f8f9fa; border-radius: 5px; }
            .warning { background: #fff3cd; border: 1px solid #ffeaa7; padding: 10px; border-radius: 5px; margin-bottom: 20px; }
            .user-info { float: right; color: white; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="nav">
                <a href="/">Inicio</a>
                <a href="/products">Productos</a>
                <a href="/search">Buscar</a>
                <a href="/login">Login</a>
                <a href="/upload">Subir Archivo</a>
                {% if session.get('username') %}
                    <span class="user-info">Bienvenido, {{ session['username'] }}! | <a href="/logout">Cerrar Sesión</a></span>
                {% endif %}
            </div>
            
            <div class="header">
                <h1>🛒 TiendaVulnerable.com</h1>
                <p>¡La tienda online más "segura" del mundo!</p>
            </div>
            
            <div class="warning">
                <strong>⚠️ ADVERTENCIA:</strong> Esta aplicación contiene vulnerabilidades intencionales para propósitos educativos y de testing de seguridad.
            </div>
            
            <div class="feature">
                <h3>🔍 Funcionalidades Disponibles:</h3>
                <ul>
                    <li><strong>Catálogo de Productos:</strong> Explora nuestros productos</li>
                    <li><strong>Sistema de Búsqueda:</strong> Encuentra lo que necesitas</li>
                    <li><strong>Autenticación:</strong> Inicia sesión en tu cuenta</li>
                    <li><strong>Subida de Archivos:</strong> Comparte tus documentos</li>
                    <li><strong>Comentarios:</strong> Deja tu opinión sobre los productos</li>
                </ul>
            </div>
            
            <div class="feature">
                <h3>👤 Cuentas de Prueba:</h3>
                <ul>
                    <li><strong>Admin:</strong> usuario: admin, contraseña: admin123</li>
                    <li><strong>Usuario:</strong> usuario: usuario1, contraseña: password</li>
                    <li><strong>Test:</strong> usuario: test, contraseña: test123</li>
                </ul>
            </div>
            
            <div class="feature">
                <h3>🎯 Objetivo:</h3>
                <p>Esta aplicación está diseñada para demostrar vulnerabilidades comunes de seguridad web. 
                Úsala para practicar técnicas de pentesting y después implementar las correcciones necesarias.</p>
            </div>
        </div>
    </body>
    </html>
    ''')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Sistema de login vulnerable"""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # VULNERABILIDAD 3: SQL Injection
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        
        # Query vulnerable a SQL injection
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        print(f"[DEBUG] Ejecutando query: {query}")  # VULNERABILIDAD: Debug info expuesta
        
        try:
            cursor.execute(query)
            user = cursor.fetchone()
            conn.close()
            
            if user:
                session['user_id'] = user[0]
                session['username'] = user[1]
                session['is_admin'] = user[4]
                return redirect('/')
            else:
                return render_template_string(LOGIN_TEMPLATE, error="Credenciales incorrectas")
        except sqlite3.Error as e:
            # VULNERABILIDAD 4: Exposición de errores de base de datos
            return render_template_string(LOGIN_TEMPLATE, error=f"Error de base de datos: {str(e)}")
    
    return render_template_string(LOGIN_TEMPLATE)

LOGIN_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Login - TiendaVulnerable.com</title>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        .container { max-width: 400px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; }
        input[type="text"], input[type="password"] { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 4px; }
        input[type="submit"] { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; width: 100%; }
        input[type="submit"]:hover { background: #0056b3; }
        .error { color: red; margin-bottom: 15px; }
        .nav-link { text-align: center; margin-top: 15px; }
        .nav-link a { color: #007bff; text-decoration: none; }
    </style>
</head>
<body>
    <div class="container">
        <h2>🔐 Iniciar Sesión</h2>
        {% if error %}
            <div class="error">{{ error }}</div>
        {% endif %}
        <form method="POST">
            <div class="form-group">
                <label for="username">Usuario:</label>
                <input type="text" id="username" name="username" required>
            </div>
            <div class="form-group">
                <label for="password">Contraseña:</label>
                <input type="password" id="password" name="password" required>
            </div>
            <input type="submit" value="Iniciar Sesión">
        </form>
        <div class="nav-link">
            <a href="/">← Volver al inicio</a>
        </div>
    </div>
</body>
</html>
'''

@app.route('/logout')
def logout():
    """Cerrar sesión"""
    session.clear()
    return redirect('/')

@app.route('/products')
def products():
    """Mostrar productos con comentarios vulnerables a XSS"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    
    # Obtener comentarios para cada producto
    cursor.execute("""
        SELECT c.comment, u.username, c.created_at, c.product_id 
        FROM comments c 
        JOIN users u ON c.user_id = u.id 
        ORDER BY c.created_at DESC
    """)
    comments = cursor.fetchall()
    conn.close()
    
    return render_template_string(PRODUCTS_TEMPLATE, products=products, comments=comments)

PRODUCTS_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Productos - TiendaVulnerable.com</title>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        .container { max-width: 1000px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .nav { background: #007bff; padding: 15px; margin: -30px -30px 30px -30px; border-radius: 8px 8px 0 0; }
        .nav a { color: white; text-decoration: none; margin: 0 15px; font-weight: bold; }
        .product { border: 1px solid #ddd; padding: 20px; margin: 15px 0; border-radius: 8px; background: #f8f9fa; }
        .price { font-size: 24px; color: #28a745; font-weight: bold; }
        .comment-form { background: white; padding: 15px; margin-top: 15px; border-radius: 5px; }
        .comment { background: #e9ecef; padding: 10px; margin: 10px 0; border-radius: 5px; }
        .form-group { margin-bottom: 10px; }
        input, textarea { width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 4px; }
        button { background: #007bff; color: white; padding: 8px 15px; border: none; border-radius: 4px; cursor: pointer; }
    </style>
</head>
<body>
    <div class="container">
        <div class="nav">
            <a href="/">Inicio</a>
            <a href="/products">Productos</a>
            <a href="/search">Buscar</a>
            <a href="/login">Login</a>
        </div>
        
        <h1>🛍️ Catálogo de Productos</h1>
        
        {% for product in products %}
        <div class="product">
            <h3>{{ product[1] }}</h3>
            <p>{{ product[2] }}</p>
            <div class="price">${{ product[3] }}</div>
            <p><strong>Categoría:</strong> {{ product[4] }}</p>
            
            {% if session.get('user_id') %}
            <div class="comment-form">
                <h4>💬 Deja tu comentario:</h4>
                <form method="POST" action="/add_comment">
                    <input type="hidden" name="product_id" value="{{ product[0] }}">
                    <div class="form-group">
                        <textarea name="comment" placeholder="Escribe tu comentario aquí..." rows="3" required></textarea>
                    </div>
                    <button type="submit">Enviar Comentario</button>
                </form>
            </div>
            {% endif %}
            
            <div class="comments">
                <h4>📝 Comentarios:</h4>
                {% for comment in comments %}
                    {% if comment[3] == product[0] %}
                    <div class="comment">
                        <strong>{{ comment[1] }}:</strong> {{ comment[0]|safe }}
                        <small>({{ comment[2] }})</small>
                    </div>
                    {% endif %}
                {% endfor %}
            </div>
        </div>
        {% endfor %}
    </div>
</body>
</html>
'''

@app.route('/add_comment', methods=['POST'])
def add_comment():
    """Agregar comentario - Vulnerable a XSS"""
    if not session.get('user_id'):
        return redirect('/login')
    
    product_id = request.form['product_id']
    comment = request.form['comment']
    user_id = session['user_id']
    created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # VULNERABILIDAD 5: Sin validación/sanitización de entrada (XSS)
    cursor.execute(
        "INSERT INTO comments (product_id, user_id, comment, created_at) VALUES (?, ?, ?, ?)",
        (product_id, user_id, comment, created_at)
    )
    conn.commit()
    conn.close()
    
    return redirect('/products')

@app.route('/search')
def search():
    """Búsqueda de productos"""
    query = request.args.get('q', '')
    results = []
    
    if query:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        
        # VULNERABILIDAD 6: Otra SQL injection en búsqueda
        search_query = f"SELECT * FROM products WHERE name LIKE '%{query}%' OR description LIKE '%{query}%'"
        print(f"[DEBUG] Query de búsqueda: {search_query}")
        
        try:
            cursor.execute(search_query)
            results = cursor.fetchall()
        except sqlite3.Error as e:
            results = [f"Error en búsqueda: {str(e)}"]
        
        conn.close()
    
    return render_template_string(SEARCH_TEMPLATE, query=query, results=results)

SEARCH_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Buscar - TiendaVulnerable.com</title>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .nav { background: #007bff; padding: 15px; margin: -30px -30px 30px -30px; border-radius: 8px 8px 0 0; }
        .nav a { color: white; text-decoration: none; margin: 0 15px; font-weight: bold; }
        .search-box { margin: 20px 0; }
        input[type="text"] { width: 70%; padding: 10px; border: 1px solid #ddd; border-radius: 4px; }
        input[type="submit"] { padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 4px; cursor: pointer; }
        .result { border: 1px solid #ddd; padding: 15px; margin: 10px 0; border-radius: 5px; background: #f8f9fa; }
        .price { color: #28a745; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <div class="nav">
            <a href="/">Inicio</a>
            <a href="/products">Productos</a>
            <a href="/search">Buscar</a>
            <a href="/login">Login</a>
        </div>
        
        <h1>🔍 Buscar Productos</h1>
        
        <div class="search-box">
            <form method="GET">
                <input type="text" name="q" value="{{ query }}" placeholder="Buscar productos...">
                <input type="submit" value="Buscar">
            </form>
        </div>
        
        {% if query %}
        <h3>Resultados para "{{ query|safe }}":</h3>
        {% if results %}
            {% for result in results %}
            <div class="result">
                {% if result is string %}
                    <p style="color: red;">{{ result }}</p>
                {% else %}
                    <h4>{{ result[1] }}</h4>
                    <p>{{ result[2] }}</p>
                    <div class="price">${{ result[3] }}</div>
                    <p><em>Categoría: {{ result[4] }}</em></p>
                {% endif %}
            </div>
            {% endfor %}
        {% else %}
            <p>No se encontraron resultados.</p>
        {% endif %}
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    """Subida de archivos sin validación"""
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template_string(UPLOAD_TEMPLATE, message="No se seleccionó ningún archivo")
        
        file = request.files['file']
        if file.filename == '':
            return render_template_string(UPLOAD_TEMPLATE, message="No se seleccionó ningún archivo")
        
        # VULNERABILIDAD 7: Sin validación de tipo de archivo
        # VULNERABILIDAD 8: Sin validación de tamaño
        # VULNERABILIDAD 9: Path traversal posible
        
        upload_dir = 'uploads'
        if not os.path.exists(upload_dir):
            os.makedirs(upload_dir)
        
        filename = file.filename
        filepath = os.path.join(upload_dir, filename)
        
        try:
            file.save(filepath)
            message = f"Archivo '{filename}' subido exitosamente a {filepath}"
        except Exception as e:
            message = f"Error al subir archivo: {str(e)}"
        
        return render_template_string(UPLOAD_TEMPLATE, message=message)
    
    return render_template_string(UPLOAD_TEMPLATE)

UPLOAD_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Subir Archivo - TiendaVulnerable.com</title>
    <meta charset="UTF-8">
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
        .container { max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        .nav { background: #007bff; padding: 15px; margin: -30px -30px 30px -30px; border-radius: 8px 8px 0 0; }
        .nav a { color: white; text-decoration: none; margin: 0 15px; font-weight: bold; }
        .form-group { margin: 20px 0; }
        input[type="file"] { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 4px; }
        input[type="submit"] { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; }
        .message { padding: 10px; margin: 15px 0; border-radius: 4px; }
        .success { background: #d4edda; border: 1px solid #c3e6cb; color: #155724; }
        .error { background: #f8d7da; border: 1px solid #f5c6cb; color: #721c24; }
    </style>
</head>
<body>
    <div class="container">
        <div class="nav">
            <a href="/">Inicio</a>
            <a href="/products">Productos</a>
            <a href="/search">Buscar</a>
            <a href="/login">Login</a>
        </div>
        
        <h1>📁 Subir Archivo</h1>
        
        {% if message %}
        <div class="message success">{{ message }}</div>
        {% endif %}
        
        <form method="POST" enctype="multipart/form-data">
            <div class="form-group">
                <label for="file">Seleccionar archivo:</label>
                <input type="file" id="file" name="file" required>
            </div>
            <input type="submit" value="Subir Archivo">
        </form>
        
        <div style="margin-top: 20px; padding: 15px; background: #fff3cd; border: 1px solid #ffeaa7; border-radius: 4px;">
            <strong>⚠️ Advertencia:</strong> Esta funcionalidad no tiene validaciones de seguridad. 
            Se puede subir cualquier tipo de archivo sin restricciones.
        </div>
    </div>
</body>
</html>
'''

@app.route('/debug')
def debug_info():
    """Página de debug que expone información sensible"""
    if not session.get('is_admin'):
        return "Acceso denegado", 403
    
    # VULNERABILIDAD 10: Exposición de información sensible
    debug_data = {
        'session': dict(session),
        'app_config': {
            'secret_key': app.secret_key,
            'debug': app.debug,
            'database': DB_NAME
        },
        'environment': dict(os.environ),
        'request_headers': dict(request.headers)
    }
    
    return jsonify(debug_data)

@app.errorhandler(404)
def page_not_found(e):
    # VULNERABILIDAD 11: Información de error expuesta
    return f"<h1>404 - Página no encontrada</h1><p>URL solicitada: {request.url}</p><p>Error: {str(e)}</p>", 404

@app.errorhandler(500)
def internal_error(e):
    # VULNERABILIDAD 12: Stack trace expuesto
    return f"<h1>500 - Error interno</h1><p>Error: {str(e)}</p><pre>{e}</pre>", 500

if __name__ == '__main__':
    # Inicializar base de datos
    init_db()
    
    # VULNERABILIDAD 13: Debug mode habilitado en producción
    # VULNERABILIDAD 14: Servidor accesible desde cualquier IP
    app.run(host='0.0.0.0', port=5000, debug=True)