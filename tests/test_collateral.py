import unittest,math,tempfile
from collateral import *
class Tests(unittest.TestCase):
 def test_flat(self):self.assertEqual(price_band([100]*3,24,66)['lower'],100)
 def test_horizon(self):self.assertLess(price_band([100,101,99],24,72)['lower'],price_band([100,101,99],24,24)['lower'])
 def test_positive_bounds(self):self.assertGreater(price_band([100,200,50],24,66)['lower'],0)
 def test_bad_price(self):
  for x in [0,-1,float('nan'),float('inf'),True]:
   with self.assertRaises(ValueError):price_band([100,x,101],24,66)
 def test_bad_horizon(self):
  with self.assertRaises(ValueError):price_band([100,101,102],0,66)
 def test_short(self):
  with self.assertRaises(ValueError):price_band([1,2],24,66)
 def test_haircut(self):self.assertAlmostEqual(compounded_haircut(.1,.1,0),.19)
 def test_bad_discount(self):
  with self.assertRaises(ValueError):compounded_haircut(1,0,0)
 def test_unknown(self):self.assertEqual(evidence_gate('PASS','PASS','UNKNOWN','PASS','PASS')['status'],'INCOMPLETE')
 def test_failed(self):self.assertEqual(evidence_gate('FAIL','PASS','UNKNOWN','PASS','PASS')['status'],'BLOCKED')
 def test_ready_not_approval(self):self.assertTrue(evidence_gate(*['PASS']*5)['not_credit_approval'])
 def test_lookahead(self):
  a=walk_forward([.01,.02,.03,.9],3);self.assertEqual(a['rows'][0]['threshold'],.03);self.assertEqual(a['breaches'],1)
 def test_no_current_leak(self):self.assertEqual(walk_forward([.01,.02,.03,.01],3)['rows'][0]['threshold'],walk_forward([.01,.02,.03,.9],3)['rows'][0]['threshold'])
 def test_csv_interval(self):
  with tempfile.NamedTemporaryFile(mode='w+',suffix='.csv') as f:
   f.write('timestamp,price\n2026-01-01T00:00:00+00:00,100\n2026-01-02T00:00:00+00:00,101\n2026-01-03T00:00:00+00:00,102\n');f.flush();self.assertEqual(load_prices(f.name)[1],24)
 def test_bad_state(self):
  with self.assertRaises(ValueError):evidence_gate('yes',*['PASS']*4)

class MoreTests(unittest.TestCase):
 def test_irregular_csv_rejected(self):
  with tempfile.NamedTemporaryFile(mode='w+',suffix='.csv') as f:
   f.write('timestamp,price\n2026-01-01T00:00:00+00:00,100\n2026-01-02T00:00:00+00:00,101\n2026-01-04T00:00:00+00:00,102\n');f.flush()
   with self.assertRaises(ValueError):load_prices(f.name)
 def test_naive_time_rejected(self):
  with tempfile.NamedTemporaryFile(mode='w+',suffix='.csv') as f:
   f.write('timestamp,price\n2026-01-01T00:00:00,100\n');f.flush()
   with self.assertRaises(ValueError):load_prices(f.name)
 def test_future_does_not_rewrite_past(self):
  a=walk_forward([.01,.02,.03,.04,.05],3)['rows'][0];b=walk_forward([.01,.02,.03,.04,.99],3)['rows'][0];self.assertEqual(a,b)
 def test_fraction_nan_rejected(self):
  with self.assertRaises(ValueError):compounded_haircut(float('nan'),0,0)
 def test_zero_loss_haircut(self):self.assertEqual(compounded_haircut(0,0,0),0)
