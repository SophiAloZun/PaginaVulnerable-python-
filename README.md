# 🛒 TiendaVulnerable.com

## 📖 Descripción
Aplicación web educativa desarrollada en Python Flask que contiene múltiples vulnerabilidades de seguridad web intencionalmente implementadas para propósitos de aprendizaje y testing de seguridad.

## ⚠️ ADVERTENCIA
**Esta aplicación es INTENCIONALMENTE INSEGURA. NO la uses en entornos de producción.**

## 🎯 Propósito
- Aprendizaje de vulnerabilidades de seguridad web
- Práctica de técnicas de pentesting
- Demostración de análisis de vulnerabilidades
- Comparación antes/después de implementar mitigaciones

## 📋 Vulnerabilidades Incluidas
- **SQL Injection** (múltiples instancias)
- **Cross-Site Scripting (XSS)**
- **Subida de archivos sin validación**
- **Exposición de información sensible**
- **Contraseñas en texto plano**
- **Configuración insegura**
- **Path Traversal**
- **Y más...**

Ver `VULNERABILIDADES.md` para detalles completos.

## 🚀 Instalación y Ejecución

### Prerequisitos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o descargar el proyecto:**
```bash
cd "c:\Users\SophiaAlonso(Contrac\Desktop\pagina vulnerable"
```

2. **Crear entorno virtual (recomendado):**
```bash
python -m venv .venv
.venv\Scripts\activate
```

3. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

4. **Ejecutar la aplicación:**
```bash
python app.py
```

5. **Acceder a la aplicación:**
- Abrir navegador en: http://localhost:5000
- La base de datos se crea automáticamente al primer inicio

## 👤 Cuentas de Prueba
- **Administrador:** `admin` / `admin123`
- **Usuario regular:** `usuario1` / `password`  
- **Usuario test:** `test` / `test123`

## 🧪 Funcionalidades para Probar
1. **Login con SQL Injection**
2. **Búsqueda vulnerable**
3. **Comentarios con XSS**
4. **Subida de archivos sin validación**
5. **Información de debug expuesta**

## 📁 Estructura del Proyecto
```
pagina vulnerable/
├── app.py                 # Aplicación principal Flask
├── requirements.txt       # Dependencias Python
├── VULNERABILIDADES.md    # Documentación detallada
├── README.md             # Este archivo
├── vulnerable_app.db     # Base de datos SQLite (se crea automáticamente)
└── uploads/              # Directorio de archivos subidos (se crea automáticamente)
```

## 🔍 Análisis de Vulnerabilidades

### Herramientas Recomendadas para Testing:
- **OWASP ZAP** - Proxy de interceptación y scanner
- **Burp Suite Community** - Testing manual de seguridad web
- **SQLMap** - Testing automatizado de SQL injection
- **Nikto** - Scanner de vulnerabilidades web
- **Bandit** - Análisis estático de código Python

### Ejemplo de Uso con OWASP ZAP:
1. Configurar proxy en navegador (127.0.0.1:8080)
2. Navegar por la aplicación
3. Ejecutar spider automático
4. Ejecutar scanner activo
5. Revisar alertas encontradas

## 🛡️ Próximos Pasos
1. **Análisis:** Usar herramientas de scanning para identificar vulnerabilidades
2. **Documentación:** Registrar todos los hallazgos
3. **Mitigación:** Implementar correcciones de seguridad
4. **Comparación:** Evaluar la mejora en la seguridad

## 📚 Recursos Educativos
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP WebGoat](https://owasp.org/www-project-webgoat/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)
- [SANS Secure Coding Practices](https://www.sans.org/white-papers/2172/)

## ⚖️ Uso Responsable
Este proyecto debe usarse únicamente para:
- Educación en seguridad informática
- Testing en entornos controlados
- Desarrollo de habilidades de seguridad

**NO uses este código en aplicaciones reales o entornos de producción.**

## 📞 Soporte
Para propósitos educativos solamente. Consulta la documentación de vulnerabilidades para detalles específicos de cada problema de seguridad implementado.