"""RC3-A generated home fragments. No prices, policies, or photographs are changed."""
from pathlib import Path
import html,re

def apply_home_layout(root,source,config):
    replacements={'HOTLINE':config['hotlineDisplay'],'PHONE':config['phoneInternational']}
    for key in ['header','hero','catalog']:
        template=(root/'tools/mau'/('home-'+key+'.mau.html')).read_text(encoding='utf-8')
        for name,value in replacements.items():template=template.replace('{{'+name+'}}',html.escape(str(value),quote=True))
        pattern=r'<!-- RC3A:'+key+r':start -->.*?<!-- RC3A:'+key+r':end -->'
        if len(re.findall(pattern,source,re.S))!=1:raise ValueError('Thiếu hoặc trùng vùng giao diện RC3-A: '+key)
        source=re.sub(pattern,lambda _: '<!-- RC3A:'+key+':start -->\n'+template+'\n<!-- RC3A:'+key+':end -->',source,count=1,flags=re.S)
    from premium import home_extras
    return home_extras(root,source,config)
