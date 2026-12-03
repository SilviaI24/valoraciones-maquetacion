# LinkedIn semanal — captación de viviendas en Gijón

Un post a la semana, muy bueno, con el precio medio Sol Data como ancla y una historia humana como motor.

## Cómo funciona (3 pasos)

1. **Redactar + corregir (automático)**
   ```bash
   python generar_post.py
   ```
   Coge el siguiente tema `pendiente` de `calendario.md`, descarga los datos del mes de la API de Gijón
   (precio por barrio, stock, compradores, días de venta, previsión, Euríbor), y pasa por dos agentes:
   - `prompts/redactor.md` escribe el borrador.
   - `prompts/corrector.md` comprueba cada cifra contra los datos, afina el gancho, el tono y el formato.
   Deja el post en `posts/AAAA-MM-DD-tema.txt` y las notas del corrector al lado.

2. **Revisión humana (2 minutos)** — leer el post y las notas. Si algo no convence, editar el `.txt`.

3. **Publicar (1 clic)** — abrir `publicar.html` y pulsar **Copiar y abrir LinkedIn**: abre LinkedIn
   con el texto ya escrito en tu perfil. Para la página de empresa, el texto queda copiado: "Crear publicación" y pegar.

## Archivos
- `calendario.md` — 12 semanas de temas (DATO / VIDA / GIJÓN). Estado: pendiente → borrador → listo → publicado.
- `prompts/estilo.md` — la voz de la marca: emoción con objetividad. Lo leen los dos agentes.
- `posts/` — posts listos. Las semanas 1-3 ya están escritas y revisadas.

## Requisitos
```bash
pip install anthropic requests
ant auth login   # o ANTHROPIC_API_KEY
```
Si la API de Gijón pide token fuera de este entorno: `GIJON_API_TOKEN`.

## Publicación 100 % automática (más adelante)
La API de LinkedIn permite publicar en una página de empresa, pero exige una app aprobada
(Community Management API). Mientras tanto, el botón de `publicar.html` mantiene una revisión humana
antes de publicar, que en un tema tan sensible como una herencia es una ventaja.
