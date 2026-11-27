import json, urllib.parse, urllib.request
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.conf import settings

@login_required
def forecast(request):
    profile=getattr(request.user,'profile',None)
    default_city=(profile.location if profile and profile.location else 'Mumbai')
    city=request.GET.get('city',default_city).strip()[:100]
    result=None; error=None
    try:
        geo_url='https://geocoding-api.open-meteo.com/v1/search?'+urllib.parse.urlencode({'name':city,'count':1,'language':'en','format':'json'})
        with urllib.request.urlopen(geo_url,timeout=8) as r: geo=json.loads(r.read().decode())
        places=geo.get('results') or []
        if not places: raise ValueError('Location not found. Try a nearby city or district.')
        place=places[0]
        url='https://api.open-meteo.com/v1/forecast?'+urllib.parse.urlencode({'latitude':place['latitude'],'longitude':place['longitude'],'current':'temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m','daily':'weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max','timezone':'auto','forecast_days':5})
        with urllib.request.urlopen(url,timeout=8) as r: data=json.loads(r.read().decode())
        daily=data.get('daily',{})
        days=[{'date':daily.get('time',[])[i],'high':daily.get('temperature_2m_max',[])[i],'low':daily.get('temperature_2m_min',[])[i],'rain':daily.get('precipitation_probability_max',[])[i]} for i in range(len(daily.get('time',[])))]
        result={'place':f"{place['name']}, {place.get('admin1','')} {place.get('country','')}",'current':data.get('current',{}),'days':days}
    except Exception as exc: error=str(exc)
    return render(request,'weather/forecast.html',{'city':city,'result':result,'error':error})
