# python test_divergence.py  (منطق چهار نوع واگرایی را با RSI دستی بررسی می‌کند)
import numpy as np,pandas as pd,divergence as d
def build(a_price,b_price,a_rsi,b_rsi,kind):
    n=40;base=100.0
    p=np.full(n,base);r=np.full(n,50.0)
    sgn=-1 if kind=="low" else 1
    for i in range(n):
        p[i]=base+(5 if kind=="low" else -5)
    A,B=10,28
    p[A]=a_price;p[B]=b_price;r[A]=a_rsi;r[B]=b_rsi
    df=pd.DataFrame({"low":p,"high":p,"close":p,"rsi":r})
    return df
d.config.RECENT_BARS=10
cases=[("low",90,85,30,40,"bull","regular"),("low",90,95,30,20,"bull","hidden"),
("high",110,115,70,60,"bear","regular"),("high",110,105,70,80,"bear","hidden"),
("low",90,95,30,40,None,None),("high",110,105,70,60,None,None)]
for kind,pa,pb,ra,rb,dr,st in cases:
    df=build(pa,pb,ra,rb,kind)
    res=[x for x in d.detect_rsi_divergences(df)]
    got=[(x["direction"],x["subtype"]) for x in res]
    print(kind,pa,pb,"->",got,"OK" if got==([(dr,st)] if dr else []) else "FAIL")
