import json
from collateral import price_band,compounded_haircut,evidence_gate,walk_forward
if __name__=='__main__':
 print(json.dumps({'synthetic':True,'band':price_band([100,101,99,100,98,101],24,66),
 'stress_haircut':compounded_haircut(.12,.05,.03),
 'evidence':evidence_gate('PASS','PASS','UNKNOWN','PASS','UNKNOWN'),
 'backtest':walk_forward([.01,.02,.03,.01,.02,.08,.01,.04],4)},indent=2))
