"""Trusted, independently specified examples for public simulation."""
EXAMPLES = {
 'adder': ('4-bit adder', 'input [3:0] a,b; output [4:0] y;', 'assign y = {1\'b0,a} + {1\'b0,b};', [('a',4),('b',4)],5, lambda a,b:a+b),
 'mux': ('2:1 multiplexer', 'input a,b,s; output y;', 'assign y = s ? b : a;', [('a',1),('b',1),('s',1)],1, lambda a,b,s:b if s else a),
 'fulladder': ('Full adder', 'input a,b,cin; output [1:0] y;', 'assign y = {1\'b0,a}+{1\'b0,b}+{1\'b0,cin};', [('a',1),('b',1),('cin',1)],2,lambda a,b,cin:a+b+cin),
 'comparator': ('4-bit comparator', 'input [3:0] a,b; output [2:0] y;', 'assign y = {a>b,a==b,a<b};', [('a',4),('b',4)],3,lambda a,b:4 if a>b else 2 if a==b else 1),
 'alu': ('4-bit ALU', 'input [3:0] a,b; input [1:0] op; output [3:0] y;', 'assign y = op==0 ? a+b : op==1 ? a-b : op==2 ? a&b : a|b;', [('a',4),('b',4),('op',2)],4,lambda a,b,op:(a+b,a-b,a&b,a|b)[op]&15),
}
from itertools import product

def example(key):
    title,decl,logic,ports,w,oracle=EXAMPLES[key]
    names=[n for n,_ in ports]; dut='circuit'; tb='tb'; cases=list(product(*(range(2**bits) for _,bits in ports)))
    design=f'module {dut}({", ".join(names+["y"])});\n  {decl}\n  {logic}\nendmodule\n'
    lines=['`timescale 1ns/1ps','module tb;']+[f'  reg [{bits-1}:0] {n};' if bits>1 else f'  reg {n};' for n,bits in ports]+[f'  wire [{w-1}:0] y;' if w>1 else '  wire y;', '  integer errors = 0;', '  circuit dut ('+', '.join(f'.{n}({n})' for n in names+['y'])+');','  initial begin','    $dumpfile("wave.vcd"); $dumpvars(0,tb);']
    rows=[]
    for values in cases:
        expected=oracle(*values); rows.append(dict(zip(names+['expected'],[*values,expected])))
        lines += ['    '+' '.join(f'{n} = {bits}\'d{v};' for (n,bits),v in zip(ports,values))+' #10;', f'    if (y !== {w}\'d{expected}) begin errors = errors + 1; $display("FAIL case {len(rows)}"); end']
    lines += [f'    $display("RESULT total={len(rows)} errors=%0d", errors);','    $finish;','  end','endmodule']
    return dict(title=title, module=dut, test_module=tb, verilog=design,testbench='\n'.join(lines)+'\n', truth=rows, example=key, source='Built-in reference design')
