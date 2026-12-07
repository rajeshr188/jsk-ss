"""Synthetic HTTPS client, outside the three serving-container budgets."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from http.cookies import SimpleCookie
from io import BytesIO
import json
from pathlib import Path
import secrets
import ssl
from threading import Event, Lock
import time
import urllib.request

class FormFields(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {}
        self.select = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'input' and attrs.get('type') == 'hidden' and attrs.get('name'):
            self.fields[attrs['name']] = attrs.get('value','')
        if tag == 'select':
            self.select = attrs.get('name')
        if tag == 'option' and self.select and attrs.get('value'):
            if self.select not in self.fields or 'selected' in attrs:
                self.fields[self.select] = attrs['value']

    def handle_endtag(self, tag):
        if tag == 'select': self.select = None


def upload_image(base, context, owner_cookie):
    """Real Wagtail multipart upload and CSRF, processed by the serving worker."""
    from PIL import Image
    stream = BytesIO()
    Image.new('RGB',(4000,3000),color=(180,140,70)).save(stream,format='JPEG')
    url = base + '/cms/images/add/'
    request = urllib.request.Request(url, headers={'Cookie':owner_cookie})
    with urllib.request.urlopen(request,context=context,timeout=60) as response:
        if response.geturl() != url: raise AssertionError('CMS upload form redirected away')
        form = FormFields(); form.feed(response.read().decode())
        cookies = SimpleCookie()
        for value in response.headers.get_all('Set-Cookie',[]): cookies.load(value)
    token = form.fields['csrfmiddlewaretoken']
    cookie = owner_cookie + '; csrftoken=' + cookies['csrftoken'].value
    fields = form.fields | {'title':'Synthetic capacity upload'}
    boundary = 'jsk-capacity-' + secrets.token_hex(12)
    parts = []
    for name,value in fields.items():
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode())
    parts.extend([f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="synthetic-capacity.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'.encode(),
        stream.getvalue(), f'\r\n--{boundary}--\r\n'.encode()])
    request = urllib.request.Request(url,data=b''.join(parts), headers={'Cookie':cookie,
        'Origin':base,'Referer':url,'Content-Type':'multipart/form-data; boundary=' + boundary})
    at = time.monotonic()
    with urllib.request.urlopen(request,context=context,timeout=90) as response:
        body = response.read()
        if response.geturl() == url or b'Synthetic capacity upload' not in body:
            raise AssertionError('CMS upload did not show the saved image')
    return {'source_pixels':12000000,'multipart_bytes':sum(map(len,parts)),
        'seconds':round(time.monotonic()-at,3)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['ready','verify','traffic','upload'])
    parser.add_argument('--config',type=Path,default=Path('/synthetic/client.json'))
    args=parser.parse_args()
    config=json.loads(args.config.read_text())
    if config.get('synthetic') is not True or config['base']!='https://caddy:8443':
        raise RuntimeError('Only the internal synthetic HTTPS target is permitted')
    context=ssl.create_default_context(cafile='/synthetic/cert.pem')
    paths=[('/health/ready/',''),('/plans/',''),
        *[(p,config['owner_cookie']) for p in config['owner_paths']],
        *[(p,config['customer_cookie']) for p in config['customer_paths']]]
    def visit(item):
        path,cookie=item; at=time.monotonic()
        url=config['base']+path
        request=urllib.request.Request(url,headers={'Cookie':cookie})
        with urllib.request.urlopen(request,context=context,timeout=30) as response:
            body=response.read()
            if response.status!=200 or response.geturl()!=url:
                raise AssertionError('HTTP status or authentication redirect: '+path)
        return {'path':path,'seconds':round(time.monotonic()-at,4),'bytes':len(body)}
    if args.action=='ready':
        result={'response':visit(('/health/ready/',''))}
    elif args.action=='upload':
        result=upload_image(config['base'],context,config['owner_cookie'])
    elif args.action=='verify':
        result={'responses':[visit(item) for item in paths]}
    else:
        seconds=config['seconds']
        if not 120<=seconds<=1800: raise ValueError('Invalid sustained duration')
        stop=Event(); lock=Lock(); timings=[]; failures=[]
        deadline=time.monotonic()+seconds
        def client(offset):
            index=offset
            while not stop.is_set() and time.monotonic()<deadline:
                try:
                    value=visit(paths[index%len(paths)])
                    with lock: timings.append(value)
                except Exception as error:
                    with lock: failures.append(type(error).__name__+': '+str(error))
                    stop.set()
                index+=1
                stop.wait(1)
        with ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(client,(0,4)))
        result={'responses':timings,'failures':failures}
    print('CAPACITY_CLIENT='+json.dumps(result),flush=True)

if __name__=='__main__': main()
