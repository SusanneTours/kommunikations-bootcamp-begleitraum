import pathlib,re
r=pathlib.Path(__file__).parent
css=(r/'base.css').read_text().replace('</style>',(r/'extra.css').read_text()+'\n'+(r/'extra2.css').read_text()+'\n</style>')
n=len(list((r.parent/'folien').glob('*.jpg')))
js=(r/'app.js').read_text().replace('__FOLIEN__',str(n))
body=(r/'body.html').read_text()
head='''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#190333">
<meta name="robots" content="noindex">
<title>Begleitraum · Kommunikations-Bootcamp für Führungskräfte</title>
'''
out=head+css+'\n</head>\n'+body.split('<footer')[0]+'\n<script>\n'+js+'\n</script>\n<footer'+body.split('<footer',1)[1]+'</body>\n</html>\n'
(r.parent/'index.html').write_text(out)
print(len(out),n)
