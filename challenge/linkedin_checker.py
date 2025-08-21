from collections import namedtuple
import re

with open('specifications.txt', 'rt') as file:
    specifications = file.read()

specs = namedtuple('specs', 'range regex')
#specs range builtin module
#specs regex from re.compile

def get_linkedin_dict():
    '''Convert specifications into a dict where:
       keys: feature
       values: specs namedtuple'''
    spec_pars = re.compile(r'feature:\s(.*)\n\s{4}[^\d]*(\d+)[^\d]*(\d+).*\n\s{4}.*:\s*(.*)')
    parse = spec_pars.findall(specifications)    
    spec_dict = {}
    for p in parse:
        spec_dict[p[0]] = specs(range(int(p[1]), int(p[2])), f'[^{p[3].replace(" ", "")}]')
    return spec_dict

def check_linkedin_feature(feature_text, url_or_login):
    '''Raise a ValueError if the url_or_login isn't login or custom_url
       If feature_text is valid, return True otherwise return False'''
    spec_dict = get_linkedin_dict()
    if url_or_login not in spec_dict.keys():
        raise ValueError(f'{url_or_login} is not in the feature list')
    spec = spec_dict[url_or_login]
    # length test
    if (len(feature_text) < spec.range.start or len(feature_text) > spec.range.stop):
        return False
    # email test    
    if url_or_login == 'login':
        email_chk = re.compile(r'.*@.*[.](?:com|gov|net)')
        if len(email_chk.findall(feature_text)) < 1:
            return False
    # illegal character test
    chars_chk = re.compile(rf'{spec.regex}')
    if url_or_login == 'login':
        feature_text = feature_text.replace('@', '')    
    if len(chars_chk.findall(feature_text)) > 0:        
        return False
    

    return True
