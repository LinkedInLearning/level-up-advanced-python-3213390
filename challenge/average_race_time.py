# Source of data: https://www.arrs.run/
# This dataset has race times for women 10k runners from the Association of Road Racing Statisticians

import re
import datetime

def get_data():
    """Return content from the 10k_racetimes.txt file"""
    with open('10k_racetimes.txt', 'rt') as file:
        content = file.read()
    return content

def get_rhines_times():
    """Return a list of Jennifer Rhines' race times"""
    races = get_data()
    races_raw = races.splitlines()
    rhines_times = []
    for l in races_raw:
        if ('Jennifer Rhines' in l):
            rhines_times.append(re.findall("\\d{2}:\\S+", l)[0])
    return rhines_times

def get_average():
    """Return Jennifer Rhines' average race time in the format:
       mm:ss:M where :
       m corresponds to a minutes digit
       s corresponds to a seconds digit
       M corresponds to a milliseconds digit (no rounding, just the single digit)"""
    racetimes = get_rhines_times()
    total_time = datetime.timedelta(0)
    for t in racetimes:
        mins, secs = t.split(':')        
        time = datetime.timedelta(minutes=int(mins), seconds=float(secs))
        total_time += time
    avg_time = (total_time / len(racetimes)).total_seconds()
    avg_mins = int(avg_time / 60)
    avg_secs = avg_time % 60   

    return f'{avg_mins}:{avg_secs:.1f}'
    