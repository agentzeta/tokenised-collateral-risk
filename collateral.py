"""Scenario analysis, not a validated credit model. Python standard library only."""
import math, statistics, csv
from datetime import datetime

def positive(x):
    if type(x) not in (int,float) or not math.isfinite(x) or x<=0: raise ValueError('finite positive number required')
    return x

def fraction(x):
    if type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<1:raise ValueError('fraction must be in [0,1)')
    return x

def price_band(prices, observation_hours, horizon_hours, z=2.33):
    """Zero log-drift, IID scaling scenario; NOT a calibrated confidence interval."""
    if len(prices)<3:raise ValueError('at least three equally spaced prices required')
    for x in prices:positive(x)
    positive(observation_hours);positive(horizon_hours);positive(z)
    sigma=statistics.stdev(math.log(y/x) for x,y in zip(prices,prices[1:]))
    width=z*sigma*math.sqrt(horizon_hours/observation_hours)
    if width>700:raise ValueError('scenario exceeds numerical range')
    return {'lower':prices[-1]*math.exp(-width),'upper':prices[-1]*math.exp(width),
            'observation_hours':observation_hours,'horizon_hours':horizon_hours,
            'period_log_volatility':sigma,'assumption':'IID zero-log-drift scenario; gaps and jumps unmodelled'}

def compounded_haircut(market_loss,liquidity_discount,redemption_discount):
    """User-supplied multiplicative stress discounts, not empirical capital advice."""
    return 1-math.prod(1-fraction(x) for x in (market_loss,liquidity_discount,redemption_discount))

def evidence_gate(legal_rights,transferability,redemption,oracle,liquidation):
    values=locals()
    if any(x not in ('PASS','FAIL','UNKNOWN') for x in values.values()):raise ValueError('invalid evidence state')
    status='BLOCKED' if 'FAIL' in values.values() else 'INCOMPLETE' if 'UNKNOWN' in values.values() else 'REVIEW_READY'
    return {'status':status,'checks':dict(values),'not_credit_approval':True}

def walk_forward(losses,window=20,quantile=.95):
    """Threshold uses past observations only; reports empirical breach counts."""
    if type(window)!=int or window<2 or len(losses)<=window:raise ValueError('insufficient history')
    if type(quantile) not in (int,float) or not math.isfinite(quantile) or not 0<quantile<=1:raise ValueError('invalid quantile')
    for x in losses:
        if type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<1:raise ValueError('invalid loss')
    rows=[]
    for i in range(window,len(losses)):
        past=sorted(losses[i-window:i]);threshold=past[math.ceil(quantile*window)-1]
        rows.append({'index':i,'threshold':threshold,'observed':losses[i],'breach':losses[i]>threshold})
    return {'observations':len(rows),'breaches':sum(r['breach'] for r in rows),'rows':rows,
            'limitation':'Small samples and dependent observations invalidate nominal confidence claims'}

def load_prices(path):
    with open(path,newline='') as stream: rows=list(csv.DictReader(stream))
    out=[];last=None;interval=None
    for r in rows:
        t=datetime.fromisoformat(r['timestamp'])
        if t.tzinfo is None:raise ValueError('timezone required')
        p=positive(float(r['price']))
        if last is not None:
            dt=(t-last).total_seconds()
            if dt<=0 or (interval is not None and dt!=interval):raise ValueError('timestamps must be ordered and equally spaced')
            interval=dt
        out.append(p);last=t
    if len(out)<3:raise ValueError('insufficient rows')
    return out,interval/3600
