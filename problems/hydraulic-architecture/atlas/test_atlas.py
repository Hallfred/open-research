"""Independent counts, row consistency, reproducible exports and unit checks."""
import csv
import json
import math
from pathlib import Path
import tempfile
import unittest
import atlas as a

class AtlasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = list(a.generate())
        cls.stats = a.summarize(cls.rows)
        cls.forms = {r['key']:r for r in cls.rows}

    def test_counts_by_hand(self):
        # 5 singles and 25 ordered pairs vs 5 singles and 15 multisets.
        self.assertEqual(len(self.rows), (5+25)*2*2*4*3)
        self.assertEqual(len(self.forms), (5+15)*2*2*4*3)
        self.assertEqual(self.stats['counts'], {a.PASS:(2+2*(4+4))*4,
                                                a.WAIT:72, a.FAIL:1296})
        self.assertEqual(self.stats['unique'], {a.PASS:(2+2*(4+3))*4,
                                                a.WAIT:64, a.FAIL:832})
        self.assertEqual(self.stats['relaxed'], (2+2*(4+10))*4)
        self.assertEqual(self.stats['duplicate_passes'], 8)

    def test_by_allowed_inlets(self):
        # Independent positive list, no calls to generator rule helpers.
        valid = {'open':{'J','JJ'}, 'filled':{'D','G','A','B','DD','DG','GG'}}
        for r in self.rows:
            expected = a.FAIL
            if ''.join(sorted(r['feeds'])) in valid[r['port']] and (
                    r['port']=='filled' or r['drop']=='zero'):
                if r['receiver']=='Pending':
                    expected = a.WAIT
                elif (r['receiver']=='Catch') == (r['port']=='open'):
                    expected = a.PASS
            self.assertEqual(r['status'], expected, r)
            self.assertEqual(bool(r['codes']), expected == a.FAIL)
            self.assertEqual(r['physics'], a.WAIT)

    def test_permutation_and_graph(self):
        for r in self.rows:
            t = a.make_record(r['feeds'][::-1],r['port'],r['drop'],r['route'],r['receiver'])
            self.assertEqual(r,dict(t,feeds=r['feeds']))
            self.assertEqual(a.graph(r),a.graph(t))
            g = a.graph(r)
            n = len(r['feeds'])
            self.assertEqual(len(g['nodes']), 3+n)
            self.assertEqual(len(g['edges']), 2*n+1)
            for u, v in g['edges']:
                self.assertIn(u,g['nodes'])
                self.assertIn(v,g['nodes'])
                self.assertLess(u,v)
            visits={'0':1}
            for v in sorted(g['nodes'])[1:]:
                visits[v]=sum(visits[i] for i,j in g['edges'] if j==v)
            self.assertEqual(visits['3'], n)
            self.assertIn(('2','3'),g['edges'])

    def test_all_reasons(self):
        self.assertEqual(self.stats['reasons'],{'R1':768,'R2':912,'R3':360,'R4':480})
        self.assertEqual(self.stats['overlaps'],824)
        self.assertEqual(self.forms['AJ-O-P-2-D']['codes'],'R1+R2+R3+R4')
        self.assertEqual(self.forms['J-O-Z-1-P']['status'],a.WAIT)
        self.assertEqual(self.forms['JJ-O-Z-3-C']['status'],a.PASS)

    def test_speed_conventions(self):
        model, prototype = a.reference()
        self.assertAlmostEqual(prototype['N_QE'],0.073,delta=0.0005)
        for s in (model,prototype):
            self.assertAlmostEqual(s['sigma'],s['N_QE']*math.tau)
            self.assertAlmostEqual(s['n_q']*math.tau/60/s['g']**0.75,s['sigma'])
            # Simultaneously scale head by 4 and flow by 8.
            self.assertAlmostEqual(s['sigma'], a.speeds(s['rpm'],8*s['Q'],4*s['H'])['sigma'])
        for v in (0,-1,float('nan'),float('inf')):
            with self.assertRaises(ValueError):
                a.speeds(375,v,377)

    def test_serialization(self):
        with tempfile.TemporaryDirectory() as folder:
            d=Path(folder)
            a.build(d)
            first=json.loads((d/'run.json').read_text(encoding='utf-8'))
            a.build(d)
            for name,expected in first['sha256'].items():
                self.assertEqual(a.digest(d/name),expected)
            data=json.loads((d/'catalogue.json').read_bytes())
            self.assertEqual(data['stats'],self.stats)
            with (d/'encodings.csv').open(encoding='utf-8') as f:
                self.assertEqual(list(csv.DictReader(f)), self.rows)
            self.assertEqual(sum(len(i['encodings']) for i in data['forms']),len(self.rows))
            page=(d/'Hydraulic-Atlas.html').read_text(encoding='utf-8')
            self.assertEqual(json.loads(page.split('const D=',1)[1].split(';\nconst $=',1)[0]),data)
            self.assertIn(first['run_id'],page)

if __name__=='__main__':
    unittest.main()
