"""serveur.py [port] : le jeu à essayer, http://127.0.0.1:8761/#m2 ou #g2. Sert d'abord ce qu'on a fabriqué (jeu/sortie/m2.js, jeu/sortie/lien/), et prend tout le reste au jeu en ligne (gardé dans jeu/sortie/cache). Rien n'est publié."""
import http.server,os,sys,time,urllib.request
O=os.path.dirname(os.path.abspath(__file__));J=os.path.dirname(O)+'/sortie/';C=J+'cache/';SITE='https://gabrielceppi1-blip.github.io/combat/';os.makedirs(C+'f',exist_ok=True)
T={'html':'text/html; charset=utf-8','js':'text/javascript','json':'application/json'}
class H(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def do_HEAD(s): s.do_GET()  # la mesure des ms de la page
    def do_GET(s):
        p=s.path.split('?')[0].lstrip('/') or 'index.html'
        if '..' in p: return s.send_error(400)
        for q in(J+'lien/'+p,J+p if p in('m2.js','m2.dev.js') else '',C+p):
            if q and os.path.isfile(q): b=open(q,'rb').read();break
        else:
            b=None
            for k in range(4):
                try: b=urllib.request.urlopen(SITE+p,timeout=60).read();break
                except urllib.error.HTTPError as e: return s.send_error(e.code)
                except Exception: time.sleep(1+k)
            if b is None: return s.send_error(502)
            os.makedirs(os.path.dirname(C+p),exist_ok=True);t=C+p+'.%d'%time.time_ns();open(t,'wb').write(b);os.replace(t,C+p)
        c=200;n=len(b);r=s.headers.get('Range')
        s.send_response(206 if r else 200)
        if r: a,z=r.split('=')[1].split('-');a=int(a or 0);z=int(z) if z else n-1;s.send_header('Content-Range','bytes %d-%d/%d'%(a,z,n));b=b[a:z+1]
        s.send_header('Content-Type',T.get(p.rsplit('.',1)[-1],'application/octet-stream'));s.send_header('Content-Length',str(len(b)));s.send_header('Cache-Control','no-store');s.end_headers();s.command=='HEAD' or s.wfile.write(b)
if __name__=='__main__':
    s=http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1]) if len(sys.argv)>1 else 8761),H);print('prêt',flush=True);s.serve_forever()
