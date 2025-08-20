import re

italics = re.compile(r'<em>(.*?)</em>')
spaces = re.compile(r'\s+')
paragraph = re.compile(r'<p>(.*?)</p>')
url = re.compile(r'<a href="(.*?)">(.*?)</a>')


def html2markdown(html):
    '''Take in html text as input and return markdown'''
    output = italics.sub(r'*\1*', html)
    output = spaces.sub(r' ', output)
    output = paragraph.sub(r'\1\n\n', output)
    output = url.sub(r'[\2](\1)', output)
    return output.strip()