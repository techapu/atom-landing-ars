# Guía de Despliegue - Archivo Histórico Salesiano

Esta guía detalla los pasos para desplegar la nueva Landing Page en el servidor Atom (Apache/PHP).

## 1. Contenido del Paquete
El despliegue consiste en solo dos elementos clave que deben copiarse a la raíz web del servidor (`/var/www/html/`):
1.  `index.html`: La página principal con todos los datos incrustados.
2.  `images/`: Carpeta que contiene subcarpeta `fondos/` con las imágenes optimizadas.

## 2. Preparación del Paquete
Desde tu máquina local, crea un archivo comprimido con lo necesario (o usa el que ya generamos `deploy_paquete.tar.gz`):

```bash
tar -czvf deploy_paquete.tar.gz index.html images/fondos
```

## 3. Subir al Servidor
Copia el archivo comprimido al servidor mediante SCP:

```bash
# Reemplaza 'usuario' y la IP según corresponda
scp deploy_paquete.tar.gz usuario@181.197.198.42:~
```

## 4. Instalación en el Servidor
Conéctate por SSH y descomprime los archivos en el directorio web:

```bash
ssh usuario@181.197.198.42

# Ir al directorio web (comúnmente /var/www/html)
cd /var/www/html/

# (Opcional) Hacer backup del index actual si existe
if [ -f index.html ]; then sudo mv index.html index.html.bak; fi

# Descomprimir (sudo es necesario para escribir en /var/www/html)
sudo tar -xzvf ~/deploy_paquete.tar.gz
```

Esto dejará la estructura así:
- `/var/www/html/index.html` (Nueva Landing)
- `/var/www/html/images/fondos/...` (Imágenes)
- `/var/www/html/index.php` (Atom original, intacto)

## 5. Configurar Prioridad (DirectoryIndex)
Para que al entrar a `http://181.197.198.42/` se vea la nueva landing en lugar de Atom, Apache debe priorizar `index.html`.

1.  Edita la configuración de Apache o el `.htaccess`:
    ```bash
    sudo nano /etc/apache2/mods-enabled/dir.conf
    # O busca en el .htaccess de /var/www/html/
    ```

2.  Asegúrate de que `index.html` esté **antes** que `index.php`:
    ```apache
    DirectoryIndex index.html index.php index.cgi ...
    ```

3.  Reinicia Apache:
    ```bash
    sudo systemctl restart apache2
    ```

## 6. Permisos de Archivos
Asegura que el usuario del servidor web (`www-data`) pueda leer los archivos nuevos:

```bash
sudo chown -R www-data:www-data /var/www/html/index.html /var/www/html/images
sudo chmod 644 /var/www/html/index.html
sudo chmod -R 755 /var/www/html/images
```

## 7. Verificación
Accede a `http://181.197.198.42/`. Deberías ver la nueva interfaz.
- Prueba el buscador.
- Verifica que las imágenes carguen.
- Haz clic en el botón "Acceso Atom" para confirmar que puedes entrar al sistema antiguo.
