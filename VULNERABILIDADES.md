# 🔐 TiendaVulnerable.com - Documentación de Vulnerabilidades

## 📋 Resumen
Esta aplicación web ha sido diseñada intencionalmente con múltiples vulnerabilidades de seguridad para propósitos educativos y de testing. Contiene las vulnerabilidades más comunes encontradas en aplicaciones web reales.

## 🎯 Objetivo
- Practicar técnicas de análisis de vulnerabilidades
- Aprender a identificar problemas de seguridad comunes
- Implementar mitigaciones efectivas
- Comparar antes y después de las correcciones de seguridad

## ⚠️ ADVERTENCIA
**NO uses esta aplicación en un entorno de producción. Contiene vulnerabilidades graves que pueden comprometer la seguridad de tu sistema.**

## 🔍 Vulnerabilidades Implementadas

### 1. **Clave Secreta Débil y Hardcodeada** (CWE-798)
- **Ubicación:** `app.secret_key = 'secreto123'` (línea 8)
- **Descripción:** La clave secreta de Flask está hardcodeada y es débil
- **Impacto:** Permite falsificar sesiones y tokens CSRF
- **Prueba:** Analizar el código fuente revela la clave

### 2. **Contraseñas en Texto Plano** (CWE-256)
- **Ubicación:** Función `init_db()` (líneas 52-54)
- **Descripción:** Las contraseñas se almacenan sin cifrado
- **Impacto:** Exposición completa de credenciales si se compromete la BD
- **Prueba:** Acceder a la base de datos SQLite directamente

### 3. **Inyección SQL en Login** (CWE-89)
- **Ubicación:** Función `login()` (línea 79)
- **Descripción:** Query SQL construida con concatenación directa
- **Impacto:** Acceso no autorizado, extracción de datos, modificación de BD
- **Prueba:** 
  ```
  Usuario: admin'--
  Contraseña: cualquier_cosa
  ```
  O bypass completo: `' OR '1'='1'--`

### 4. **Exposición de Errores de Base de Datos** (CWE-209)
- **Ubicación:** Función `login()` (línea 91)
- **Descripción:** Los errores SQL se muestran al usuario
- **Impacto:** Revelación de estructura de la base de datos
- **Prueba:** Usar payloads SQL malformados para generar errores

### 5. **Cross-Site Scripting (XSS)** (CWE-79)
- **Ubicación:** Template `PRODUCTS_TEMPLATE` (línea 193) - `{{ comment[0]|safe }}`
- **Descripción:** Los comentarios se renderizan sin sanitización
- **Impacto:** Ejecución de JavaScript malicioso en el navegador
- **Prueba:** Comentario: `<script>alert('XSS')</script>`

### 6. **Inyección SQL en Búsqueda** (CWE-89)
- **Ubicación:** Función `search()` (línea 218)
- **Descripción:** Query de búsqueda vulnerable a SQL injection
- **Impacto:** Similar a la vulnerabilidad #3
- **Prueba:** Búsqueda: `' UNION SELECT 1,username,password,1,1 FROM users--`

### 7. **Subida de Archivos sin Validación de Tipo** (CWE-434)
- **Ubicación:** Función `upload_file()` (líneas 285-295)
- **Descripción:** Acepta cualquier tipo de archivo sin validación
- **Impacto:** Subida de malware, shells web, scripts maliciosos
- **Prueba:** Subir un archivo .php o .exe

### 8. **Sin Validación de Tamaño de Archivo** (CWE-770)
- **Ubicación:** Función `upload_file()`
- **Descripción:** No hay límite de tamaño para archivos subidos
- **Impacto:** Ataques de denegación de servicio por agotamiento de disco
- **Prueba:** Intentar subir archivos muy grandes

### 9. **Path Traversal** (CWE-22)
- **Ubicación:** Función `upload_file()` (línea 293)
- **Descripción:** Nombre de archivo usado directamente sin sanitización
- **Impacto:** Escritura de archivos en ubicaciones no autorizadas
- **Prueba:** Nombre de archivo: `../../../malicious.txt`

### 10. **Exposición de Información Sensible** (CWE-200)
- **Ubicación:** Función `debug_info()` (líneas 329-342)
- **Descripción:** Endpoint debug expone configuración y variables de entorno
- **Impacto:** Revelación de secretos, configuración interna
- **Prueba:** Acceder a `/debug` como administrador

### 11. **Información de Error Expuesta** (CWE-209)
- **Ubicación:** Manejador 404 (línea 346)
- **Descripción:** Páginas de error revelan información interna
- **Impacto:** Reconocimiento y mapeo de la aplicación
- **Prueba:** Acceder a URLs que no existen

### 12. **Stack Trace Expuesto** (CWE-209)
- **Ubicación:** Manejador 500 (línea 350)
- **Descripción:** Errores internos muestran stack traces completos
- **Impacto:** Revelación de estructura interna del código
- **Prueba:** Provocar un error interno en la aplicación

### 13. **Modo Debug Habilitado en Producción** (CWE-489)
- **Ubicación:** `app.run()` (línea 358)
- **Descripción:** Flask ejecutándose en modo debug
- **Impacto:** Consola interactiva accesible, recarga automática
- **Prueba:** Provocar una excepción y acceder a la consola debug

### 14. **Servidor Accesible desde Cualquier IP** (CWE-284)
- **Ubicación:** `app.run(host='0.0.0.0')` (línea 358)
- **Descripción:** Aplicación expuesta en todas las interfaces de red
- **Impacto:** Acceso no restringido desde redes externas
- **Prueba:** Acceder desde otras máquinas en la red

## 🧪 Cómo Probar las Vulnerabilidades

### 1. **Ejecutar la Aplicación:**
```bash
cd "c:\Users\SophiaAlonso(Contrac\Desktop\pagina vulnerable"
python app.py
```

### 2. **Acceder a la Aplicación:**
- URL: http://localhost:5000
- URLs de prueba:
  - http://localhost:5000/login
  - http://localhost:5000/search?q=test
  - http://localhost:5000/upload
  - http://localhost:5000/debug (requiere login admin)

### 3. **Cuentas de Prueba:**
- **Admin:** usuario: `admin`, contraseña: `admin123`
- **Usuario regular:** usuario: `usuario1`, contraseña: `password`
- **Usuario test:** usuario: `test`, contraseña: `test123`

### 4. **Payloads de Prueba:**

#### SQL Injection (Login):
```
Usuario: admin'--
Contraseña: cualquiera

Usuario: ' OR '1'='1'--
Contraseña: cualquiera
```

#### XSS (Comentarios):
```html
<script>alert('XSS Vulnerable!')</script>
<img src="x" onerror="alert('XSS')">
<svg onload="alert('XSS')">
```

#### SQL Injection (Búsqueda):
```
' UNION SELECT 1,username,password,1,1 FROM users--
'; DROP TABLE products; --
' AND 1=0 UNION SELECT 1,version(),database(),1,1--
```

## 🛡️ Próximos Pasos
1. Ejecutar herramientas de análisis de vulnerabilidades
2. Documentar todos los hallazgos
3. Implementar las correcciones de seguridad
4. Crear la versión mitigada para comparación

## 📚 Referencias
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- CWE Database: https://cwe.mitre.org/
- OWASP Testing Guide: https://owasp.org/www-project-web-security-testing-guide/