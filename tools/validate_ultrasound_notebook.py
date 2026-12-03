"""Execute ultrasound notebook and verify physical limits and widget callbacks."""
import json, contextlib, io, os
os.environ.setdefault('MPLBACKEND','Agg')
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
BUILD=ROOT/'build'/'ultrasound'
BUILD.mkdir(parents=True,exist_ok=True)
n=json.loads((ROOT/'notebooks'/'04_ultrasound_interfaces.ipynb').read_text())
ns={}
for i,c in enumerate(n['cells']):
 if c['cell_type']=='code':
  with contextlib.redirect_stdout(io.StringIO()):
   exec(compile(c['source'],f'cell-{i}','exec'),ns)
  print('Executed cell',i,flush=True)
for z0,z1 in [(1.63,1.38),(1.63,1.63),(1.63,.0004),(1.63,7.8)]:
 rp,tp,R,T=ns['interface_coefficients'](z0,z1)
 assert np.isclose(R+T,1)
 assert np.isclose(1+rp,tp)
f=ns['layer_echoes']
a=f(20,5,2.5,5,2,0)
assert np.allclose(a['times'],[40/1.54,50/1.54])
assert np.isclose(a['amplitudes'][1],-(1-a['rp']**2)*a['rp'])
b=f(30,5,2.5,5,2,0)
assert np.allclose(b['times']-a['times'],20/1.54)
m=f(20,5,1.63,5,2,0)
assert np.all(m['rf']==0)
loss=f(20,5,2.5,5,2,.5)
assert np.allclose(loss['loss_db'],[10,12.5])
assert np.allclose(loss['amplitudes']/a['amplitudes'],10**(-np.array([10,12.5])/20))
rev=f(20,5,7.8,5,2,0,True)
assert np.allclose(np.diff(rev['times'][1:]),10/1.54)
assert np.allclose(rev['amplitudes'][2:]/rev['amplitudes'][1:-1],rev['rp']**2)
# Exercise callbacks, extremes, and matched layer without introducing nondeterministic noise.
for preset in ns['preset_values']:
 ns['interface_preset'].value=preset
for preset in ns['layer_preset'].options:
 ns['layer_preset'].value=preset
ns['layer_frequency'].value=10
ns['layer_cycles'].value=1
ns['layer_attenuation'].value=1
ns['layer_tgc'].value=True
res=ns['current_layer']()
assert np.isfinite(res['rf']).all() and np.isfinite(res['db']).all()
assert np.array_equal(f(20,5,2.5,5,2,0)['rf'],a['rf'])
# Restore representative views for visual inspection.
ns['interface_preset'].value='Soft tissue → lower-Z tissue'
ns['layer_preset'].value='Separated echoes'
for name in ['interface_plot','layer_plot']:
 blob=bytes(ns[name].value);assert blob.startswith(b'\x89PNG')
 (BUILD/(name+'.png')).write_bytes(blob)
assert not ns['plt'].get_fignums()
print('PASS interface conservation, signed coefficients, times, transmissions, losses, matched layer, reverberation, callbacks, finite extremes, repeatability',flush=True)
print('Homework echo amplitudes:',a['amplitudes'],flush=True)
