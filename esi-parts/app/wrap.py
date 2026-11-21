import sys
src = sys.argv[1] if len(sys.argv) > 1 else 'e-maker.html'
out = sys.argv[2] if len(sys.argv) > 2 else 'pub/index.html'
body = open(src).read()
head = ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
        'body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style></head><body>\n')
open(out, 'w').write(head + body + '\n</body></html>\n')
print('wrapped')
