#!/usr/bin/env python3

import datetime, random

#ip="192.168.145.249" # komora
# functions to generate sensor values
#def sensor1():
#  return ("00000000",19.00+random.randint(0,99)/100,95.10+random.randint(0,99)/100)
#def sensor2():
#  return ("00000000",-99.9,-99.9)

ip="192.168.145.248" # beton
# functions to generate sensor values
def sensor1():
  return ("00000000",20.00+random.randint(0,99)/100,40.00+random.randint(0,999)/100)
def sensor2():
  return ("00000000",20.00+random.randint(0,99)/100,60.00+random.randint(0,399)/100)

today = datetime.date.today()
year=today.year
log_daily_hours=[8,15]
# generate log for 12 years before
for y in range(year-12,year+1):
  f=open(f"thlog{y}.csv","w")
  f.write('"DATETIME" "ADDR" "SERIAL1" "T1" "RH1" "SERIAL2" "T2" "RH2"\n')
  f.write('"[local]" "[IP]" "[HEX]" "[°C]" "[%]" "[HEX]" "[°C]" "[%]"\n')
  days=(datetime.date(y+1,1,1)-datetime.date(y,1,1)).days
  for d in range(0,days):
    date=datetime.date(y,1,1)+datetime.timedelta(d)
    for h in log_daily_hours:
      s1=sensor1()
      s2=sensor2()
      f.write(f'"{str(date)} {h:02}:00:00" "{ip}" "{s1[0]}" {s1[1]:.2f} {s1[2]:.2f} "{s2[0]}" {s2[1]:.2f} {s2[2]:.2f}\n')
  f.close()
  