import json,re,os,collections
P={'BTC':r'\bBitcoin\b|\bBTC\b','ETH':r'\bEthereum\b|\bETH\b|\bEther\b','SOL':r'\bSolana\b|\bSOL\b','HYPE':r'\bHyperliquid\b|\bHYPE\b',
'SUI':r'\bSUI\b|\bSui\b','ENA':r'\bEthena\b|\bENA\b','TON':r'\bToncoin\b|\bTON\b','BNB':r'\bBNB\b','DOGE':r'\bDogecoin\b|\bDOGE\b',
'LTC':r'\bLitecoin\b|\bLTC\b','AVAX':r'\bAvalanche\b|\bAVAX\b','TRX':r'\bTRON\b|\bTRX\b','XRP':r'\bXRP\b','WLFI':r'\bWLFI\b|World Liberty Financial',
'IP':r'Story Protocol|\$IP\b|\bIP tokens?\b','TAO':r'\bBittensor\b|\bTAO\b','WLD':r'\bWorldcoin\b|\bWLD\b','LINK':r'\bChainlink\b',
'ZEC':r'\bZcash\b|\bZEC\b','HBAR':r'\bHedera\b|\bHBAR\b','ADA':r'\bCardano\b','INJ':r'\bInjective\b|\bINJ\b','SEI':r'\bSEI\b','FET':r'\bFET\b',
'CRO':r'\bCronos\b|\bCRO\b','TRUMP':r'\$TRUMP\b','BONK':r'\bBONK\b','XLM':r'\bStellar\b|\bXLM\b','NEAR':r'\bNEAR Protocol\b','ZRO':r'\bLayerZero\b',
'ATH':r'\bAethir\b','PENGU':r'\bPENGU\b|Pudgy Penguins','AVNT':r'\bAvantis\b','DOT':r'\bPolkadot\b','APT':r'\bAptos\b','CC':r'\bCanton Coin\b'}
H=json.load(open('hits.json')); rows=[]
for h in H:
  p='txt/'+h['id'].replace(':','_')+'.txt'
  if not os.path.exists(p): continue
  t=open(p,encoding='utf8').read()
  c={k:len(re.findall(v,t)) for k,v in P.items()}
  s=sorted(c.items(),key=lambda x:-x[1])
  if s[0][1]>=5 and s[0][1]>=2*max(1,s[1][1]): rows.append((h['date'],h['cik'],h['name'][:45],s[0][0],s[0][1],h['items']))
ev={}
for r in sorted(rows):
  k=(r[1],r[3])
  if k not in ev: ev[k]=r
E=sorted(ev.values())
for r in E: print(r[0],r[3].ljust(5),r[4],r[2])
print(len(E),collections.Counter(r[3] for r in E))
json.dump([dict(date=r[0],cik=r[1],name=r[2],token=r[3]) for r in E],open('eventos.json','w'),indent=0)
