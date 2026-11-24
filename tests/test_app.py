import unittest, shutil, tempfile
from pathlib import Path
from examples import example,EXAMPLES
from server import simulate,parse_vcd
class TestExamples(unittest.TestCase):
    def test_counts(self):
        for name,n in [('adder',256),('mux',8),('fulladder',8),('comparator',256),('alu',1024)]:
            d=example(name);self.assertEqual(len(d['truth']),n);self.assertIn('RESULT total='+str(n),d['testbench'])
    def test_oracles(self):
        self.assertEqual(example('adder')['truth'][-1]['expected'],30)
        self.assertEqual(example('fulladder')['truth'][-1]['expected'],3)
        self.assertEqual(example('comparator')['truth'][0]['expected'],2)
    def test_vcd(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'wave.vcd';p.write_text('$timescale\n 1ps\n$end\n$scope module tb $end\n$var wire 1 ! y $end\n$upscope $end\n$enddefinitions $end\n#0\n0!\n#10\n1!\n');d=parse_vcd(p);self.assertEqual(d['timescale'],'1ps');self.assertEqual(d['signals'][0]['changes'],[[0,'0'],[10,'1']])
    @unittest.skipUnless(all(shutil.which(x) for x in ['iverilog','vvp','yosys','dot']),'EDA tools not installed')
    def test_real_eda(self):
        for k in EXAMPLES:
            r=simulate(example(k));self.assertEqual(r['compile'],'passed',r['log']);self.assertEqual(r['simulation'],'passed',r['log']);self.assertEqual(r['synthesis'],'passed',r['log']);self.assertTrue(r['schematic']);self.assertTrue(r['waveform'])
