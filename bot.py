import urllib.request, json

def get_closes(s):
    url=f"https://query1.finance.yahoo.com/v8/finance/chart/{s}?range=6mo&interval=1d"
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    d=json.loads(urllib.request.urlopen(req).read())
    c=d["chart"]["result"][0]["indicators"]["quote"][0]["close"]
    return [x for x in c if x is not None]

def score(c):
    p=c[-1]; ma20=sum(c[-20:])/20; ma50=sum(c[-50:])/50
    g=[max(c[i]-c[i-1],0) for i in range(-14,0)]
    l=[max(c[i-1]-c[i],0) for i in range(-14,0)]
    rsi=100-(100/(1+(sum(g)/14)/((sum(l)/14) or 0.0001)))
    s=0
    s+=30 if ma20>ma50 else -30
    s+=20 if c[-1]>c[-2] else -20
    if 45<rsi<65: s+=20
    elif 35<rsi<55: s-=20
    s+=15 if p>ma20 else -15
    return p,rsi,s

markets=[("EURUSD","EURUSD=X"),("GBPUSD","GBPUSD=X"),("GOLD","GC=F"),("BTCUSD","BTC-USD"),("ETHUSD","ETH-USD"),("SOLUSD","SOL-USD"),("US30","^DJI"),("NAS100","^IXIC"),("OIL","CL=F")]

print("=== TRADING AI v2 ===")
for name,sym in markets:
    try:
        p,rsi,s=score(get_closes(sym))
        d="BUY" if s>=60 else "SELL" if s<=-60 else "WAIT"
        print(f"{name} {p:.4f} RSI {rsi:.0f} SCORE {s} {d}")
    except Exception as e:
        print(name,"error",e)
