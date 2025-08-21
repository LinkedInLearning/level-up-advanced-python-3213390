from collections import namedtuple

with open('olympics.txt', 'rt', encoding='utf-8') as file:    
    olympics = file.read()

medal = namedtuple('medal', ['City', 'Edition', 'Sport', 'Discipline', 'Athlete', 'NOC', 'Gender',
       'Event', 'Event_gender', 'Medal'])

medals = [medal(*(l.split(';'))) for l in olympics.splitlines()[1::]] #Complete this - medals is a list of medal namedtuples

def get_medals(**kwargs):
    '''Return a list of medal namedtuples '''
    
    # filtered_medals = medals.copy()
    # for k in kwargs.keys():
    #     output = []
    #     for m in filtered_medals:
    #         if eval(f'm.{k}') == kwargs[k]:
    #             output.append(m)
    #     filtered_medals = output
    # return output
    return [m for m in medals if all(getattr(m, key) == value for key, value in kwargs.items())]
