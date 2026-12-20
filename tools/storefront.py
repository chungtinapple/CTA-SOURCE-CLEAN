"""Shared, escaped HTML for customer pages. No dependencies beyond Python 3."""
import html,json

def e(value):return html.escape(str(value or ''),quote=True)
def contact(c,label='Chat Zalo ngay',secondary=False):
    return f'<a class="button{" secondary" if secondary else ""}" href="{e(c["zaloUrl"])}" target="_blank" rel="noopener noreferrer">{e(label)}</a>'
def footer(c,prefix='./'):
    from premium import page_footer
    return page_footer(c,prefix)
def header(c,prefix='./'):
    from premium import page_header
    return page_header(c,prefix)
def page(c,title,body,relative='.',description='',product=None,path='',mobilebar=''):
    prefix=relative+'/';domain=c.get('siteUrl','').rstrip('/');description=description or title+' — tư vấn trực tiếp cùng Chung Tín Apple.'
    fulltitle=title+' | Chung Tín Apple';image=(domain+'/' if domain else prefix)+'images/og/og-image.webp'
    allowindex=bool(domain and c.get('publication',{}).get('searchIndexApproved') and c.get('features',{}).get('policiesApproved'))
    meta=f'<meta name="robots" content="{"index,follow" if allowindex else "noindex,nofollow"}">'
    if domain:meta+=f'<link rel="canonical" href="{e(domain+"/"+path)}"><meta property="og:url" content="{e(domain+"/"+path)}">'
    schema={'@context':'https://schema.org','@type':'Organization','name':c['brand'],'telephone':c['phoneInternational'],'sameAs':[c['zaloUrl']]}
    if product:
        image=(domain+'/' if domain else prefix)+'images/products/'+product['id']+'.webp'
        schema={'@context':'https://schema.org','@type':'Product','name':product['name'],'description':description,'image':image,'brand':{'@type':'Brand','name':'Apple'}}
    # No Offer, review, stock, price, or inferred legal entity in metadata.
    js=json.dumps(schema,ensure_ascii=False).replace('</','<\\/')
    extra=(f'<link rel="stylesheet" href="{prefix}assets/product-detail.css"><script src="{prefix}assets/catalog.js" defer></script><script src="{prefix}assets/ct-net.js" defer></script><script src="{prefix}assets/product-detail.js" defer></script>') if product else ''
    return f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#211b1d"><title>{e(fulltitle)}</title><meta name="description" content="{e(description)}"><meta property="og:type" content="{'product' if product else 'website'}"><meta property="og:title" content="{e(fulltitle)}"><meta property="og:description" content="{e(description)}"><meta property="og:image" content="{e(image)}">{meta}<script type="application/ld+json">{js}</script><link rel="stylesheet" href="{prefix}assets/storefront.css"><link rel="stylesheet" href="{prefix}assets/rc3a.css"><script src="{prefix}assets/navigation.js" defer></script><script src="{prefix}assets/public-config.js" defer></script><script src="{prefix}assets/ct-core.js" defer></script><script src="{prefix}assets/page.js" defer></script>{extra}<link rel="stylesheet" href="{prefix}assets/premium.css"><link rel="stylesheet" href="{prefix}assets/typography.css"><link rel="stylesheet" href="{prefix}assets/refinement-e21.css"><link rel="stylesheet" href="{prefix}assets/premium-e22.css"><link rel="stylesheet" href="{prefix}assets/shopping-e3.css"><script src="{prefix}assets/shopping-e3.js" defer></script><script src="{prefix}assets/premium.js" defer></script></head><body class="ct-premium {'has-product-bar' if mobilebar else ''}"><a class="skip" href="#content">Đến nội dung</a>{header(c,prefix)}<main class="store-main" id="content"><nav class="breadcrumb" aria-label="Đường dẫn"><a href="{prefix}index.html">Trang chủ</a> / <a href="{prefix}index.html#ct-catalog">iPhone</a> / <span aria-current="page">{e(title)}</span></nav>{body}</main>{footer(c,prefix)}{mobilebar}</body></html>'''
