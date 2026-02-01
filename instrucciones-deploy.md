
  Como mencionaste que copiaste esto a otro directorio y falló, la causa más probable es que no copiaste la carpeta `images/` o los permisos de lectura no eran correctos.

  Aquí tienes el procedimiento estándar para desplegar esto en tu servidor Atom (que usa Apache/PHP generalmente en /var/www/html):

  Opción A: Reemplazo Total (Landing Page)
  Si quieres que esta sea la página principal y que Atom quede "atrás" (accesible por botón):

   1. Backup en el servidor: Entra al servidor y mueve el index.php de Atom.

   1     ssh usuario@181.197.198.42
   2     cd /var/www/html/  # O la ruta donde esté Atom
   3     sudo mv index.php atom.php
      (Nota: Tendrás que actualizar el botón "Acceso Atom" en tu `index.html` para que apunte a `http://181.197.198.42/atom.php` o similar, si haces esto).

      Mejor alternativa: Configurar Apache para que priorice index.html.
      Edita .htaccess o la config de Apache y añade: DirectoryIndex index.html index.php. Así, si existe index.html, carga primero.

   2. Subir archivos:
      Desde tu máquina local (donde tienes rizoma/):

   1     # Copiar index y carpeta de imagenes
   2     scp -r index.html images usuario@181.197.198.42:/var/www/html/

   3. Permisos (¡Muy Importante!):
      Una vez copiado, asegúrate de que el servidor web (usuario www-data) pueda leer los archivos.

   1     ssh usuario@181.197.198.42
   2     sudo chown -R www-data:www-data /var/www/html/index.html /var/www/html/images
   3     sudo chmod -R 755 /var/www/html/images
   4     sudo chmod 644 /var/www/html/index.html

  Empaquetado para entrega:
  Voy a generar el archivo deploy_paquete.tar.gz que contiene exactamente lo que necesitas subir.
