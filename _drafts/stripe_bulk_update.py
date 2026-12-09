"""Bulk-update the store's Stripe texts (2026-12-09).

What it does, for every ACTIVE Payment Link that the store (index.html) links to:
  1. product description  -> the new text from STRIPE_TEXTS.md (no "non-refundable" wording)
  2. terms-of-service checkbox text -> the withdrawal + 18+ consent text
Nothing else (prices, currencies, names) is touched.

Run it yourself (the key never leaves your terminal):
    1. Stripe Dashboard -> Developers -> API keys -> "Create restricted key":
       Products = Write, Payment Links = Write, everything else None. Copy it (rk_live_...).
    2. PowerShell, in this folder:
         $env:STRIPE_KEY = "rk_live_..."       (paste your key)
         py -3 stripe_bulk_update.py           (DRY RUN: only lists what would change)
         py -3 stripe_bulk_update.py --apply   (does it)
         Remove-Item Env:STRIPE_KEY
    3. Delete the restricted key in the Dashboard afterwards.
No dependencies (urllib only).
"""
import base64, json, os, re, sys, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = 'https://api.stripe.com/v1'
KEY = os.environ.get('STRIPE_KEY', '').strip()
APPLY = '--apply' in sys.argv


def call(method, path, data=None):
    body = urllib.parse.urlencode(data or {}).encode() if method == 'POST' else None
    req = urllib.request.Request(API + path, data=body, method=method)
    req.add_header('Authorization', 'Basic ' + base64.b64encode((KEY + ':').encode()).decode())
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f'Stripe error {e.code} on {method} {path}: {e.read().decode()[:400]}')


def load_texts():
    md = open(os.path.join(HERE, 'STRIPE_TEXTS.md'), encoding='utf-8').read()
    consent = re.search(r'```\n(.*?)\n```', md, re.S).group(1).strip()
    desc = {}
    for line in md.splitlines():
        if line.startswith('| ') and not line.startswith('| Product') and not line.startswith('|---'):
            name, text = [c.strip() for c in line.strip('|').split('|')[:2]]
            if not text.startswith('(no change'):
                desc[name] = text
    return consent, desc


def store_slugs():
    html = open(os.path.join(HERE, '..', 'index.html'), encoding='utf-8').read()
    return set(re.findall(r'buy\.stripe\.com/(\w+)', html))


def main():
    if not KEY.startswith(('rk_', 'sk_')):
        sys.exit('Set the key first:  $env:STRIPE_KEY = "rk_live_..."  (see the top of this file)')
    consent, desc = load_texts()
    slugs = store_slugs()
    print('== %s ==' % ('APPLY' if APPLY else 'DRY RUN - nothing changes, add --apply'))
    links, after = [], None
    while True:
        q = '/payment_links?limit=100&active=true' + (f'&starting_after={after}' if after else '')
        page = call('GET', q)
        links += page['data']
        if not page.get('has_more'):
            break
        after = page['data'][-1]['id']
    done_products, n_links, n_products, missing = set(), 0, 0, []
    for pl in links:
        slug = pl['url'].rstrip('/').rsplit('/', 1)[-1]
        if slug not in slugs:
            continue
        items = call('GET', f"/payment_links/{pl['id']}/line_items?limit=10")['data']
        for it in items:
            prod_id = it['price']['product']
            if prod_id in done_products:
                continue
            done_products.add(prod_id)
            prod = call('GET', f'/products/{prod_id}')
            new = desc.get(prod['name'])
            if new is None:
                if prod['name'] != 'Verified Merchant Pass':
                    missing.append(prod['name'])
                continue
            if (prod.get('description') or '') != new:
                print(f"  product  {prod['name']}: description updated")
                n_products += 1
                if APPLY:
                    call('POST', f'/products/{prod_id}', {'description': new})
        tos = ((pl.get('custom_text') or {}).get('terms_of_service_acceptance') or {}).get('message')
        if tos != consent:
            print(f"  link     {slug} ({', '.join(i['description'] for i in items)}): checkbox text updated")
            n_links += 1
            if APPLY:
                call('POST', f"/payment_links/{pl['id']}", {
                    'consent_collection[terms_of_service]': 'required',
                    'custom_text[terms_of_service_acceptance][message]': consent,
                })
    found = {l['url'].rstrip('/').rsplit('/', 1)[-1] for l in links} & slugs
    print(f'\n{n_products} product descriptions and {n_links} checkbox texts {"changed" if APPLY else "would change"}.')
    print(f'Store links found in Stripe: {len(found)} / {len(slugs)}')
    if slugs - found:
        print('  not found (inactive or another account):', ', '.join(sorted(slugs - found)))
    if missing:
        print('  products with no new text in STRIPE_TEXTS.md (left as they are):', ', '.join(missing))


if __name__ == '__main__':
    main()
