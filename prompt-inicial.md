Crea la versión definitiva y ultra-minimalista de la landing page del Archivo Histórico Salesiano.

Requisitos exactos:
- Un solo archivo HTML (nada de carpetas ni assets externos salvo CDNs)
- Usar Tailwind CSS vía CDN
- Usar HTMX vía CDN para: 
   - búsqueda en vivo (al tipear busca en los fondos y filtra las cards)
   - carrusel de destacados sin JavaScript (usa scroll-snap + botones HTMX si hace falta)
   - carga progresiva de más cards al hacer scroll (opcional pero genial)
- Diseño inspirado en https://www.atom-new.unito.it/ + https://archivoiiac.untref.edu.ar/
- Header hero con título grande, subtítulo y barra de búsqueda prominente
- Grilla de cards (máximo 3-4 por fila en desktop) con foto, nombre completo y años de vida si los tengo
- Al hacer clic en cualquier parte de la card → abre el fondo correspondiente en AtoM
- Footer simple con copyright y contacto
- Todo el código debe pesar menos de 40 KB

Lista de fondos (luego definimos bien los slugs, voy a necesitar ayuda para "extraerlos" yo desde el atom manualmente quiza, por ahora son placeholders):

1. P. Beauvoir → fondo-maria-beauvoir
2. P. Milanesio → fondo-milanesio  
3. P. Fagnano → fondo-fagnano
4. P. Bernabé → fondo-bernabe
5. P. De Agostini → fondo-agostini
6. P. Bonacina → fondo-bonacina
7. P. Pedemonte → fondo-pedemonte
8. P. Milanesio → fondo-milanesio
9. P. García → fondo-garcia
10. P. del Carmen → fondo-del-carmen

Para las fotos, usa imágenes reales en dominio público o de alta calidad (busca en Wikimedia Commons los retratos históricos de cada uno). Si no existe foto buena, usa un placeholder elegante con sus iniciales sobre fondo #003087.

Destacados del carrusel: Beauvoir, De Agostini y Fagnano.

Genera el archivo HTML completo ahora.
