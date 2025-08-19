import re

def html2markdown(html):
    '''Take in html text as input and return markdown'''
    '<em>...</em>'
    html = html.replace('<em>', '*')
    html = html.replace('</em>', '*')
    'Consecutive spaces and line breaks'
    html = html.replace('\n', ' ')
    html = re.sub('\\s{2,}', ' ', html)
    html = re.sub('\\s{2,}', ' ', html)
    'Paragraphs'
    paragraphs = re.findall('<p>(.*?)</p>', html)
    if len(paragraphs) > 0:        
        html = ''
        for p in paragraphs:
            html += p + '\n\n'
        html = html[:-2]
    'URLS'
    def get_md_url(m):   
        url, text = re.findall('<a href="(.*?)">(.*?)</a>', m.group(1))[0]
        # url = m.group(1)
        # text = m.group(2)
        return f'[{text}]({url})'
    html = re.sub('(<a href=.*?</a>)', get_md_url, html)

    return html