#!/usr/bin/env python3
"""
Check frontend index, backend /api/products/ (with Origin header), list first products and fetch first image.
Run from repo root with: py -3 backend\scripts\check_servers.py
"""
import urllib.request
import urllib.error
import json
import sys

def try_get(url, headers=None, timeout=10):
    req = urllib.request.Request(url)
    if headers:
        for k,v in headers.items():
            req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            content = r.read()
            status = getattr(r, 'status', None) or 200
            hdrs = dict(r.getheaders())
            return True, status, hdrs, content
    except Exception as e:
        return False, str(e), None, None


def main():
    print('== Server checks (frontend: http://localhost:5500, backend: http://127.0.0.1:8000) ==')

    ok, status, hdrs, content = try_get('http://localhost:5500/index.html', timeout=5)
    if ok:
        print('Frontend index: {}'.format(status))
    else:
        print('Frontend index error:', status)

    ok, status, hdrs, content = try_get('http://127.0.0.1:8000/api/products/', headers={'Origin':'http://localhost:5500'}, timeout=10)
    if not ok:
        print('API error:', status)
        print('\n== End checks ==')
        sys.exit(1)

    print('API status:', status)
    cors = hdrs.get('Access-Control-Allow-Origin') or hdrs.get('access-control-allow-origin')
    print('CORS Access-Control-Allow-Origin:', cors)

    try:
        txt = content.decode('utf-8')
        j = json.loads(txt)
    except Exception as e:
        print('Failed to parse API JSON:', e)
        j = None

    if not j:
        print('API returned no products or invalid JSON')
        print('\n== End checks ==')
        sys.exit(1)

    print('\nFirst products:')
    for item in (j[:5] if isinstance(j, list) else []):
        print('{id} {name} -> {image}'.format(**item))

    first = j[0].get('image') if isinstance(j, list) and len(j) > 0 else None
    if first:
        if not first.lower().startswith('http'):
            imgurl = 'http://localhost:5500/' + first.lstrip('/')
        else:
            imgurl = first
        ok, status, hdrs, content = try_get(imgurl, timeout=10)
        if ok:
            print('\nFirst image fetch OK: {} -> {}'.format(status, imgurl))
        else:
            print('\nFirst image fetch error:', status, '->', imgurl)
    else:
        print('\nNo image URL available from first product')

    print('\n== End checks ==')

if __name__ == '__main__':
    main()
