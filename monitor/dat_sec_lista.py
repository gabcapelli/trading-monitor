import json,urllib.request,urllib.parse,time,sys
UA={'User-Agent':'research-script contact@example.com','Accept-Encoding':'identity'}
QS=['"treasury strategy" "private placement"','"digital asset treasury"','"treasury reserve asset" "private placement"','"crypto treasury" "private placement"']
out={}
for q in QS:
  fr=0
  while True:
    u='https://efts.sec.gov/LATEST/search-index?'+urllib.parse.urlencode({'q':q,'forms':'8-K','dateRange':'custom','startdt':'2025-01-01','enddt':'2026-12-15','from':fr},quote_via=urllib.parse.quote)
    for k in range(4):
      try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40)); break
      except Exception as e: print('retry',fr,e,file=sys.stderr); time.sleep(3)
    else: break
    hs=d['hits']['hits']
    for x in hs:
      s=x['_source']; out[x['_id']]=dict(id=x['_id'],date=s['file_date'],name=s['display_names'][0],cik=s['ciks'][0],items=s.get('items'),adsh=s['adsh'])
    fr+=len(hs); time.sleep(0.3)
    if not hs or fr>=d['hits']['total']['value'] or fr>=1000: break
  print(q,fr,file=sys.stderr)
json.dump(list(out.values()),open('hits.json','w'),indent=0)
print(len(out))
