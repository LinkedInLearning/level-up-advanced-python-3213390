# Source of data: https://www.arrs.run/
# This dataset has race times for women 10k runners from the Association of Road Racing Statisticians
# Assume a year has 365.25 days
import re
import datetime

def get_data():
    with open('10k_racetimes.txt', 'rt') as file:
        content = file.read()
    return content

def get_event_time(line):
    """Given a line with Jennifer Rhines' race times from 10k_racetimes.txt, 
       parse it and return a tuple of (age at event, race time).
       Assume a year has 365.25 days"""
    def get_dates(line):
        return re.findall(r'(\d{2}\s.{3}\s\d{4})', line)
    def get_time(line):
        return re.findall(r'\d{2}:\S+', line)[0]
    race_date, birth_date = get_dates(line)
    race_dt = datetime.datetime.strptime(race_date, "%d %b %Y")
    birth_dt = datetime.datetime.strptime(birth_date, "%d %b %Y")
    age = f'{int((race_dt - birth_dt).days / 365.25)}y{int((race_dt - birth_dt).days % 365.25)}d'
    mins, secs = get_time(line).split(':')        
    time = datetime.timedelta(minutes=int(mins), seconds=float(secs))    
    return age, time
    
def get_age_slowest_times():
    '''Return a tuple (age, race_time) where:
       age: AyBd is in this format where A and B are integers'''
    races = get_data()
    races_raw = races.splitlines()[1::]
    slowest_time = datetime.timedelta(0)  
    age = ''
    for l in races_raw:
        if ('Jennifer Rhines' in l):
            race_age, race_time = get_event_time(l)
            if race_time > slowest_time:
                slowest_time = race_time
                age = race_age

    slowest_time = slowest_time.total_seconds()
    slowest_time_mins = int(slowest_time / 60)
    slowest_time_secs = int(slowest_time % 60)
    
    slowest_time = f'{slowest_time_mins}:{slowest_time_secs}'
    return (race_age, slowest_time)