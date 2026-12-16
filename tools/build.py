"""Builds the game page for every platform from web/rat-attack.html.

    python3 tools/build.py

Writes:
  ios/RatAttack/Web/index.html        iPhone app (fonts embedded, no zoom)
  app/src/main/assets/index.html      Android app (same, plus a vibration bridge)
  docs/play/index.html                Play-in-browser page on the website
"""
import base64, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
src = open(P('web', 'rat-attack.html'), encoding='utf-8').read()
b64 = lambda f: base64.b64encode(open(P('tools', 'fonts', f), 'rb').read()).decode()
fonts = (
    "@font-face{font-family:'Press Start 2P';src:url(data:font/woff2;base64,%s) format('woff2');font-weight:400}\n"
    "@font-face{font-family:Silkscreen;src:url(data:font/woff2;base64,%s) format('woff2');font-weight:400}\n"
    "@font-face{font-family:Silkscreen;src:url(data:font/woff2;base64,%s) format('woff2');font-weight:700}\n"
) % (b64('press-start-2p-latin-400-normal.woff2'), b64('silkscreen-latin-400-normal.woff2'), b64('silkscreen-latin-700-normal.woff2'))

s = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>\n', '', src)
def rep(old, new):
    global s
    assert old in s, old[:60]
    s = s.replace(old, new)
rep('<meta name="viewport" content="width=device-width,initial-scale=1">',
    '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">')
s = s.replace('<style>\n', '<style>\n' + fonts, 1)
rep("body{margin:0;background:radial-gradient(circle at 50% 30%,#241a2e,#0d0a12 70%);color:var(--ink);font:16px/1.5 Silkscreen,monospace;overflow:hidden;height:100vh;display:grid;place-items:center}",
    "html,body{height:100%}body{margin:0;background:#07050a;color:var(--ink);font:16px/1.5 Silkscreen,monospace;overflow:hidden;height:100dvh;display:grid;place-items:center;touch-action:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent}")
assert 'googleapis' not in s

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(text)
    print('wrote', os.path.relpath(path, ROOT), len(text))

write(P('ios', 'RatAttack', 'Web', 'index.html'), s)
# Android: route the game's haptic calls (window.webkit.messageHandlers.haptic) to the app's vibrator.
shim = ("<script>if(window.AndroidHaptic&&!window.webkit){window.webkit={messageHandlers:{haptic:"
        "{postMessage:function(k){try{AndroidHaptic.buzz(String(k))}catch(e){}}}}}}</script>\n")
write(P('app', 'src', 'main', 'assets', 'index.html'), s.replace('<style>\n', shim + '<style>\n', 1))
write(P('docs', 'play', 'index.html'), s.replace('<title>', '<link rel="icon" type="image/png" href="../images/favicon.png">\n<title>', 1))
