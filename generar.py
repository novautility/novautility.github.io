# Paginas de cada app y su politica de privacidad: <app>/index.html y <app>/privacidad/index.html.
# Al agregar una app o cambiar con quien habla: editar APPS y correr  python generar.py
# Solo hechos comprobados en el codigo. Sin nombres de personas, correos ni marcas de camaras.
import html
import json
from pathlib import Path

from guias import GUIAS

FECHA = '16 de diciembre de 2026'
FECHAS = {'warden': '22 de diciembre de 2026'}  # las que cambiaron después
AQUI = Path(__file__).parent
CONTACTO = 'https://github.com/novautility/novautility.github.io/issues'

# Apps de celular que cualquiera puede bajar (Diego, 16-dic). Enlace fijo: publicar.ps1 reemplaza el archivo en cada version.
APK = {'keybit': 'Keybit.apk', 'piggy': 'Piggy.apk'}
DESCARGA = 'https://github.com/novautility/novautility.github.io/releases/download/android/'
# Warden (Diego, 21-dic: una sola app): its APK and its package are public and empty: no
# account, camera nor setting. Each person's accounts bring their cameras.
INSTALADOR = {'warden': 'Warden.apk'}
# La version del boton sale del catalogo: publicar.ps1 corre este archivo despues de cada APK publico.
VERSION = {i: j['android']['version'] for i, j in json.loads((AQUI.parent / 'Repositorio' / 'catalogo.json').read_text(encoding='utf-8-sig'))['apps'].items() if i in APK}

GOOGLE = [
    ('Qué pide a tu cuenta de Google', [
        'Solo si decides conectarla. {n} recibe tu correo y tu perfil básico (nombre y foto) para mostrar qué cuenta está conectada, '
        'y acceso a una carpeta privada que {n} crea en tu propio Google Drive.',
        '{n} no puede ver, cambiar ni borrar tus otros archivos de Drive.',
    ]),
    ('Para qué lo usa', [
        'Para guardar y recuperar un único archivo: {archivo}. {lectura}',
        'El uso y la transferencia de la información recibida de las API de Google cumplen la '
        '<a href="https://developers.google.com/terms/api-services-user-data-policy">Política de Datos del Usuario de los Servicios de '
        'las API de Google</a>, incluidos los requisitos de uso limitado. Esa información no se vende, no se usa para publicidad ni para '
        'entrenar modelos, y ninguna persona de NOVA tiene acceso a ella.',
    ]),
    ('Cómo borrar tus datos', [
        'En {n} puedes desconectar tu cuenta cuando quieras. Para borrar la copia: en la web de Google Drive, Configuración, '
        'Administrar aplicaciones, {n}, «Borrar los datos ocultos de la aplicación». Para quitar el permiso: '
        '<a href="https://myaccount.google.com/connections">conexiones de tu cuenta de Google</a>.',
        'Los datos del equipo se borran al desinstalar la app o al borrar sus datos.',
    ]),
]

APPS = {
    'nova': dict(n='NOVA', c='#7C5CFF', d='Windows', que='El gestor de la suite: instala cada aplicación, la mantiene al día y la abre.', p=[
        ('Qué guarda', ['Sus ajustes y la llave de descarga, solo en tu PC. La llave se guarda cifrada.']),
        ('Con quién se comunica', ['Con GitHub, para consultar las versiones disponibles y descargar las aplicaciones. No envía información sobre ti ni sobre tu PC.'])]),
    'keybit': dict(n='Keybit', c='#F2F2F2', d='Windows · Android', que='Gestor de contraseñas. Guarda tus cuentas cifradas en tu equipo, las sincroniza entre el PC y el celular con tu propio Google Drive y las completa en Android.', p=[
        ('Qué guarda', ['Tus cuentas, contraseñas y notas, en una bóveda cifrada dentro de tu equipo. Tu código de recuperación no se guarda ni se envía: si lo olvidas, nadie puede recuperarlo.']),
        ('Autocompletado en Android', ['Si lo activas, Keybit lee los campos de la pantalla de inicio de sesión solo para reconocer dónde va el usuario y la contraseña. Esa lectura no se guarda ni sale del celular.']),
        *GOOGLE,
        ('Con quién se comunica', ['Con Google, solo si conectas tu cuenta.', 'En Android, con la página de NOVA, alojada en GitHub, para saber si hay una versión nueva y descargarla. No envía datos tuyos; como con cualquier página, GitHub ve la dirección IP desde la que se consulta.'])], archivo='tu bóveda'),
    'kameo': dict(n='Kameo', c='#075FE5', d='Windows · Android', que='El celular como cámara web y micrófono del PC, conectado por USB.', p=[
        ('Qué guarda', ['Solo sus ajustes y un registro técnico, en tu PC.']),
        ('Cámara y micrófono', ['La imagen y el sonido pasan del celular al PC por el cable USB. Kameo no los envía por internet.']),
        ('Con quién se comunica', ['Con nadie. Kameo no usa internet.'])]),
    'sonora': dict(n='Sonora', c='#01BC68', d='Windows', que='Control del audio de Windows: dispositivos de entrada y salida, volumen por aplicación y nivel visible en la barra de tareas.', p=[
        ('Qué guarda', ['Solo sus ajustes, un registro técnico y la última prueba de micrófono que hagas, en tu PC.']),
        ('Con quién se comunica', ['Con nadie. Sonora no usa internet.'])]),
    'warden': dict(n='Warden', c='#E0A82E', d='Windows · Android', que='Cámaras de seguridad de distintos fabricantes, reunidas en una sola pantalla.', p=[
        ('Qué guarda', ['Sus ajustes, y las fotos y grabaciones que tú hagas, en tu propio equipo.',
            'En Windows, las claves de las cámaras se guardan cifradas. En Android, Warden guarda cifradas en tu celular las cuentas y los datos de cámara que escribes, para entrar por ti en cada app de cámaras y para que puedas verlos y cambiarlos. Solo los recibe la app a la que corresponden.',
            'En Android guarda también la última imagen de cada cámara, en su carpeta privada y fuera de las copias de respaldo, para mostrarla mientras carga la imagen en vivo. Cada una reemplaza a la anterior.']),
        ('Con quién se comunica', ['Con tus cámaras, directamente o mediante el servicio de cada fabricante, que tiene su propia política de privacidad. NOVA no recibe el video, el sonido ni las claves.',
            'En Android, Warden consulta la página de NOVA, alojada en GitHub, para saber si hay una versión nueva y para descargar las apps de cámaras. No envía datos tuyos; como con cualquier página, GitHub ve la dirección IP desde la que se descarga.'])]),
    'piggy': dict(n='Piggy', c='#46BF8D', d='Android', que='Registro de gastos y seguimiento de tarjetas de crédito: ciclos de facturación, fechas de pago y recordatorios. Puede guardar una copia de respaldo en tu propio Google Drive.', p=[
        ('Qué guarda', ['Tus movimientos, tarjetas, recordatorios y fotos, cifrados y solo en tu celular.']),
        *GOOGLE,
        ('Con quién se comunica', ['Con Google, solo si conectas tu cuenta. Las fotos que agregas a tus movimientos no se suben.', 'Con el Banco Central de Reserva del Perú, para consultar el tipo de cambio público. En esa consulta no va ningún dato tuyo.', 'Con la página de NOVA, alojada en GitHub, para saber si hay una versión nueva y descargarla. No envía datos tuyos; como con cualquier página, GitHub ve la dirección IP desde la que se consulta.'])], archivo='la copia de respaldo de tus movimientos', lectura='Queda en una carpeta privada, protegida por tu cuenta de Google. Si además le pones una clave de Piggy, se cifra con ella en tu celular antes de subir y Google tampoco puede leerla.'),
    'kaptor': dict(n='Kaptor', c='#D2554F', d='Windows', que='Capturas y videos de pantalla desde la bandeja: pulsas Impr Pant, eliges una zona, la marcas y la copias o guardas, o la grabas en video.', p=[
        ('Qué guarda', ['Solo sus ajustes y la última zona elegida, en tu PC. Las capturas y los videos quedan únicamente donde tú los guardes.']),
        ('Micrófono y sonido', ['Al grabar un video, y solo si tú lo activas, toma el sonido del PC y el micrófono. Va solo dentro del video, en tu PC.']),
        ('Teclado y mouse', ['Solo mientras grabas, y solo si activas «Ver teclas» o «Ver clics», lee las teclas y los clics para dibujarlos en el video. No los guarda en ningún otro lado. Por defecto solo muestra atajos (Ctrl + C…), nunca lo que escribes.']),
        ('Con quién se comunica', ['Con nadie mientras no pulses «Buscar en Google». Al pulsarlo, tu navegador envía la zona elegida a Google Lens para buscar imágenes parecidas; Kaptor no guarda copia ni la envía a ningún otro sitio.'])]),
    'sentinel': dict(n='Sentinel', c='#E8833A', d='Android', dev=True, que='Audio en vivo entre dos celulares, a cualquier distancia.', p=[
        ('Estado', ['Sentinel está en desarrollo y todavía no se distribuye. Su política completa se publicará aquí antes de la primera versión.'])]),
    'netcom': dict(n='Netcom', c='#14B8A6', d='Windows', dev=True, que='La red de casa a la vista: dispositivos conectados, consumo por equipo y control del router.', p=[
        ('Estado', ['Netcom está en desarrollo y todavía no se distribuye. Su política completa se publicará aquí antes de la primera versión.'])]),
}

# Celulares antiguos (foto de Diego, 16-dic): Chrome viejo no entiende «gap» en flex ni min()/clamp(). Separar con margin.
CSS = '''
  :root { --bg:#161616; --surface:#1F1F1F; --border:#2E2E2E; --text:#ECECEC; --muted:#A3A8B0; }
  * { box-sizing: border-box; } html { color-scheme: dark; }
  body { margin:0; background:var(--bg); color:var(--text); font:16px/1.6 "Segoe UI Variable Text","Segoe UI",system-ui,-apple-system,Roboto,sans-serif; }
  .wrap { max-width:880px; margin:0 auto; padding:32px 24px 40px; } main > p, main > ol, .lead { max-width:68ch; }
  .back { display:inline-block; margin-bottom:32px; font-size:14px; color:var(--muted); text-decoration:none; } .back:hover { color:var(--text); }
  .brand { display:flex; align-items:center; } .brand img { flex:none; margin-right:22px; width:56px; height:56px; border-radius:22%; }
  h1 { font-size:30px; line-height:1.2; margin:0; } .where,footer { color:var(--muted); font-size:14px; }
  h2 { font-size:20px; margin:44px 0 12px; } p { margin:0 0 10px; color:var(--muted); } .lead { color:var(--text); font-size:19px; margin:28px 0 20px; }
  .grid { display:grid; grid-template-columns:1fr; grid-gap:14px; } @media (min-width:600px) { .grid { grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); } }
  .card { background:var(--surface); border:1px solid var(--border); border-radius:14px; padding:18px; }
  .card h3 { font-size:16px; margin:0 0 4px; } .card p { margin:0; font-size:15px; }
  ol { margin:0; padding:0; list-style:none; counter-reset:n; }
  ol li { counter-increment:n; position:relative; padding:4px 0 14px 44px; color:var(--muted); }
  ol li::before { content:counter(n); position:absolute; left:0; top:2px; width:28px; height:28px; border-radius:50%; border:1px solid var(--a); color:var(--text); font-size:14px; font-weight:600; display:grid; place-items:center; }
  details { background:var(--surface); border:1px solid var(--border); border-radius:10px; margin-bottom:10px; }
  summary { cursor:pointer; padding:14px 18px; font-weight:600; } details p { padding:0 18px 16px; margin:0; }
  figure { margin:32px 0 0; } figure img { display:block; width:100%; height:auto; border:1px solid var(--border); border-radius:10px; } figcaption { color:var(--muted); font-size:14px; margin-top:8px; }
  .need { margin:0; padding-left:20px; color:var(--muted); } .note { border:1px solid var(--border); border-radius:10px; padding:14px 18px; color:var(--text); }
  .get { display:flex; flex-wrap:wrap; align-items:center; margin:0 0 8px; } .get span { margin:6px 0; color:var(--muted); font-size:14px; }
  .btn { display:inline-flex; align-items:center; margin:6px 14px 6px 0; background:var(--a); color:#101010; text-decoration:none; font-weight:600; font-size:15px; padding:11px 18px; border-radius:10px; } .btn svg { flex:none; width:18px; height:18px; margin-right:8px; }
  a { color:var(--a); } a.btn { color:#101010; } :focus-visible { outline:2px solid var(--a); outline-offset:2px; }
  footer { margin-top:48px; padding-top:18px; border-top:1px solid var(--border); display:flex; flex-wrap:wrap; } footer > * { margin:0 20px 6px 0; }
'''

def pagina(id, a, titulo, sub, cuerpo, ruta):
    raiz = '../' * (ruta.count('/') + 1)
    destino = AQUI / ruta / 'index.html'
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{html.escape(a['que'])}">
<link rel="icon" href="{raiz}img/{id}.png">
<style>{CSS}</style>
</head>
<body style="--a:{a['c']}">
<div class="wrap">
  <a class="back" href="{raiz}">← Todas las aplicaciones</a>
  <header class="brand"><img src="{raiz}img/{id}.png" alt=""><div><h1>{titulo}</h1><span class="where">{sub}</span></div></header>
  <main>
{cuerpo}
  </main>
  <footer><span>© 2026 NOVA Utility</span><a href="{raiz}{id}/privacidad/">Política de privacidad</a></footer>
</div>
</body>
</html>
''', encoding='utf8', newline='\n')

for id, a in APPS.items():
    f = lambda t: t.replace('{n}', a['n']).replace('{archivo}', a.get('archivo', '')).replace('{lectura}', a.get('lectura', 'Se cifra en tu equipo antes de subir, así que Google guarda el archivo pero no puede leerlo.'))
    dev = ' · En desarrollo' if a.get('dev') else ''
    g = GUIAS[id]
    sec = [f'    <p class="lead">{g["idea"]}</p>']
    if dev: sec.append(f'    <p class="note">{a["n"]} está en desarrollo y todavía no se puede descargar. Esto es lo que se busca que haga.</p>')
    if id in APK:
        sec.append(f'''    <div class="get"><a class="btn" href="{DESCARGA}{APK[id]}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="m7 10 5 5 5-5"/><path d="M5 20h14"/></svg>Descargar {a["n"]} {VERSION[id]}</a><span>Archivo APK para Android 9 o superior, 64 bits</span></div>''')
    if id in INSTALADOR:
        sec.append(f'''    <div class="get"><a class="btn" href="{DESCARGA}{INSTALADOR[id]}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="m7 10 5 5 5-5"/><path d="M5 20h14"/></svg>Descargar Warden</a><span>Solo para Android 10 o superior, 64 bits.</span></div>''')
    for img, pie, w, h in g.get('img', []):
        sec.append(f'    <figure><img src="../img/{img}" width="{w}" height="{h}" alt="{pie}"><figcaption>{pie}</figcaption></figure>')
    sec.append('    <h2>Qué puedes hacer</h2>\n    <div class="grid">\n' + '\n'.join(f'      <div class="card"><h3>{t}</h3><p>{x}</p></div>' for t, x in g['hace']) + '\n    </div>')
    pasos = lambda t, ps: f'    <h2>{t}</h2>\n    <ol>\n' + '\n'.join(f'      <li>{x}</li>' for x in ps) + '\n    </ol>'
    sec.append(pasos('Cómo funciona', g['como']))
    if id in APK: sec.append(pasos('Cómo instalarla en Android', [
        'En tu celular, abre esta página y toca el botón de descarga.',
        'Si el navegador avisa que «Este tipo de archivo puede dañar tu dispositivo», toca Descargar de todas formas. Es un aviso general para las aplicaciones que se bajan fuera de Google Play; no significa que haya encontrado un problema.',
        f'Abre el archivo {APK[id]}. Si Android lo pide, permite que tu navegador instale aplicaciones y vuelve atrás.',
        'Toca Instalar. Android puede mostrar un aviso porque la aplicación no viene de Google Play.',
        f'{a["n"]} avisa al abrir cuando hay una versión nueva: toca Actualizar y confirma. También puedes descargar el archivo otra vez e instalarlo encima, sin desinstalar. Tus datos se conservan.']))
    # 21-dic (Diego): the installer's way, with every notice Android shows on the way.
    if id in INSTALADOR: sec.append(pasos('Cómo instalarlo en Android', [
        'En tu celular, abre esta página y toca «Descargar Warden».',
        'Si Chrome avisa que el archivo puede ser dañino, toca «Descargar de todos modos». Es un aviso general para las apps que se bajan fuera de Google Play.',
        f'Abre {INSTALADOR[id]} desde el aviso de descarga o desde la app Descargas (Mis archivos). Si Android lo pide, permite que tu navegador instale aplicaciones y vuelve atrás.',
        'Si Google Play Protect pregunta, toca «Más detalles» y luego «Instalar sin analizar». No toques «Cómo funciona Play Protect»: cancela la instalación.',
        'Android muestra «Preparando la app…» por unos segundos: espera, no hace falta tocar nada.',
        'Abre Warden, lee los términos y toca «Acepto».',
        'Escribe una sola vez tus cuentas de Yoosee y EZVIZ y los datos de tu cámara de LookCam. Warden entra por ti en cada app y los guarda cifrados en tu celular.',
        'Da los permisos que pide y confirma cada app con «Instalar». Después Warden muestra las cámaras de tus cuentas, con el nombre que tienen en ellas.']))
    if 'inicio' in g: sec.append(pasos('Primeros pasos', g['inicio']))
    sec.append('    <h2>Preguntas frecuentes</h2>\n' + '\n'.join(f'    <details><summary>{q}</summary><p>{r}</p></details>' for q, r in g['dudas']))
    sec.append('    <h2>Qué necesitas</h2>\n    <ul class="need">' + ''.join(f'<li>{x}</li>' for x in g['necesita']) + '</ul>')
    sec.append(f'    <h2>Tus datos</h2>\n    <p>{a["n"]} no tiene registro, publicidad ni seguimiento, y NOVA no recibe tus datos. El detalle está en la <a href="privacidad/">política de privacidad</a>.</p>')
    pagina(id, a, a['n'], a['d'] + dev, '\n'.join(sec), id)
    partes = '\n'.join(f'    <h2>{f(t)}</h2>\n' + '\n'.join(f'    <p>{f(x)}</p>' for x in ps) for t, ps in a['p'])
    pagina(id, a, f"Privacidad de {a['n']}", f'Vigente desde el {FECHAS.get(id, FECHA)}', f'''    <p class="lead">NOVA no tiene servidores propios y no recibe tus datos.</p>
{partes}
    <h2>Cambios y contacto</h2>
    <p>Si esta política cambia, la versión nueva se publica en esta página con su fecha. Consultas: <a href="{CONTACTO}">página de NOVA en GitHub</a> (es pública: no escribas ahí datos personales).</p>
    <p><a href="../">Acerca de {a['n']}</a></p>''', f'{id}/privacidad')
