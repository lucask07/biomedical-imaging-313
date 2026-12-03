"""Original ultrasound teaching figures; no patient data or external images.
Run from any directory. Only writes the named ultrasound figures.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc
from scipy.ndimage import gaussian_filter, convolve1d
from scipy.signal import hilbert

OUT = Path(__file__).resolve().parent / 'figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.size': 15, 'axes.spines.top': False, 'axes.spines.right': False,
                     'savefig.bbox': 'tight', 'pdf.fonttype': 42})
BLUE, TEAL, ORANGE = '#173F58', '#157A80', '#B5651D'

def save(fig, name):
    fig.savefig(OUT / (name + '.pdf'))
    plt.close(fig)

q=np.logspace(-4, 4, 801)
fig,ax=plt.subplots(figsize=(10,4.6),constrained_layout=True)
ax.semilogx(q, ((q-1)/(q+1))**2, color=BLUE, lw=2.5)
ax.set(xlabel='Impedance ratio Z₂/Z₁',ylabel='Reflected intensity fraction R',ylim=(-.03,1.03))
ax.axvline(1,color='gray',lw=1,ls=':'); ax.grid(alpha=.2)
save(fig,'10_impedance')

fig,ax=plt.subplots(figsize=(9,5.2),constrained_layout=True)
ax.axhspan(0,2.5,color='#dfedf0'); ax.axhspan(-2.5,0,color='#f1e9df')
ax.axhline(0,color='black'); ax.plot([0,0],[-2.25,2.25],ls='--',color='gray')
# Ray coordinates and circular arcs use the same physical angle convention.
theta_i=30.0
theta_t=np.rad2deg(np.arcsin((1540/1450)*np.sin(np.deg2rad(theta_i))))
incident_x=2*np.tan(np.deg2rad(theta_i))
transmitted_x=2*np.tan(np.deg2rad(theta_t))
for start,end,col in [((-incident_x,2),(0,0),BLUE),((0,0),(incident_x,2),TEAL),((0,0),(transmitted_x,-2),ORANGE)]:
    ax.annotate('',xy=end,xytext=start,arrowprops={'arrowstyle':'->','lw':2.4,'color':col})
for lo,hi,col,label in [(90,90+theta_i,BLUE,'θᵢ\n30°'),
                        (90-theta_i,90,TEAL,'θᵣ\n30°'),
                        (270,270+theta_t,ORANGE,f'θₜ\n{theta_t:.1f}°')]:
    ax.add_patch(Arc((0,0),1.7,1.7,theta1=lo,theta2=hi,color=col,lw=2))
    middle=np.deg2rad((lo+hi)/2)
    ax.text(1.50*np.cos(middle),1.50*np.sin(middle),label,
            ha='center',va='center',color=col,fontsize=17)
ax.text(-2.85,2.2,'Medium 1: c₁ = 1450 m/s',fontsize=13)
ax.text(-2.85,-2.12,'Medium 2: c₂ = 1540 m/s',fontsize=13)
ax.text(.12,2.2,'Normal',color='gray',fontsize=13)
ax.set(xlim=(-3,3),ylim=(-2.4,2.5),aspect='equal'); ax.axis('off')
save(fig,'10_refraction')

fig,ax=plt.subplots(figsize=(11,4.6),constrained_layout=True)
for x,w,label,col in [(0,2.3,'Backing\n(damping)','#d5d9dc'),(2.3,1.6,'Piezoelectric\nelement','#9cc4cd'),(3.9,.55,'Matching\nlayer','#efc792'),(4.45,.45,'Gel','#d5ebda'),(4.9,3.5,'Tissue','#f2e4da')]:
    ax.add_patch(Rectangle((x,.6),w,2.2,facecolor=col,edgecolor='black'))
    if w>1: ax.text(x+w/2,1.7,label,ha='center',va='center')
    else: ax.annotate(label,xy=(x+w/2,2.8),xytext=(x+w/2+(.5 if x<4 else 1.2),3.5),ha='center',arrowprops={'arrowstyle':'-'})
ax.annotate('Transmit / receive electronics',xy=(2.9,.6),xytext=(.2,-.1),arrowprops={'arrowstyle':'->'})
ax.annotate('Sound →',xy=(7.6,1.2),xytext=(6.0,1.2),ha='center',arrowprops={'arrowstyle':'->'})
ax.set(xlim=(-.1,8.7),ylim=(-.3,4));ax.axis('off')
save(fig,'11_transducer')

angle=np.linspace(-25,25,1001)
fig,ax=plt.subplots(figsize=(10,4.4),constrained_layout=True)
for D,col in [(4,BLUE),(12,TEAL)]:
    intensity=np.sinc(D*np.sin(np.deg2rad(angle))/.308)**2
    ax.plot(angle,10*np.log10(np.maximum(intensity,1e-6)),lw=2,label=f'D = {D} mm',color=col)
ax.set(xlabel='Angle from aperture normal (degrees)',ylabel='One-way intensity (dB)',ylim=(-45,1))
ax.legend();ax.grid(alpha=.2);save(fig,'11_aperture')

# A 2D cylindrical scalar-source array; phasor convention e^(j omega t).
c=1.54; f=3; wavelength=c/f; k=2*np.pi/wavelength
xe=(np.arange(64)-31.5)*wavelength/2
xx,zz=np.meshgrid(np.linspace(-14,14,321),np.linspace(4,60,481))
focus=np.sqrt(xe**2+30**2)
field=np.zeros_like(xx,dtype=complex)
for x,L in zip(xe,focus):
    r=np.sqrt((xx-x)**2+zz**2)
    field+=np.exp(-1j*k*(r-L))/np.sqrt(r)
intensity=abs(field)**2
fig,ax=plt.subplots(figsize=(8,5.0),constrained_layout=True)
im=ax.imshow(10*np.log10(np.maximum(intensity/intensity.max(),1e-6)),extent=(-14,14,60,4),aspect='auto',cmap='viridis',vmin=-40,vmax=0)
ax.plot(0,30,'w+',ms=12,mew=2);ax.set(xlabel='Lateral position x (mm)',ylabel='Depth z (mm)')
fig.colorbar(im,ax=ax,label='One-way intensity (dB relative to maximum)')
save(fig,'11_focus')

# Idealized RF image: signed scatterers, spatial convolution, envelope, compression.
rng=np.random.default_rng(31304)
x=np.linspace(-20,20,321);z=np.linspace(0,70,561);X,Z=np.meshgrid(x,z)
scatter=rng.normal(size=X.shape)
mask=(X**2+(Z-35)**2)<7**2
scatter[mask]*=.025
axial_offset=np.arange(-12,13)*(z[1]-z[0])
# Signed Gaussian-modulated axial pulse, 3 MHz carrier (lambda=0.513 mm).
pulse=np.exp(-axial_offset**2/(2*.25**2))*np.cos(2*np.pi*axial_offset/(1.54/3))
rf=convolve1d(gaussian_filter(scatter,sigma=(0,4)),pulse,axis=0,mode='constant')
env=abs(hilbert(rf,axis=0));db=20*np.log10(np.maximum(env/env.max(),1e-6))
fig,axes=plt.subplots(1,2,figsize=(11,5),constrained_layout=True)
axes[0].imshow(np.where(mask,.025,1),extent=(-20,20,70,0),aspect='auto',cmap='gray',vmin=0,vmax=1)
axes[0].set_title('Relative scattering amplitude')
im=axes[1].imshow(db,extent=(-20,20,70,0),aspect='auto',cmap='gray',vmin=-50,vmax=0)
axes[1].set_title('Simulated envelope image')
for ax in axes: ax.set(xlabel='Lateral position x (mm)',ylabel='Depth z (mm)')
fig.colorbar(im,ax=axes[1],label='Envelope (dB)');save(fig,'12_bmode')

fig,ax=plt.subplots(figsize=(11,4.6),constrained_layout=True)
for y,h,col in [(0,2,'#e0eef1'),(2,1.3,'#eed4b4'),(3.3,1.2,'#e0eef1')]:
    ax.add_patch(Rectangle((0,y),10,h,facecolor=col,edgecolor='none'))
ax.plot([0,10],[2,2],color='black');ax.plot([0,10],[3.3,3.3],color='black')
ax.add_patch(Rectangle((.5,-.25),1.2,.25,color=BLUE));ax.text(1.1,-.45,'Probe',ha='center')
ax.text(8,.9,'Medium 0: Z₀');ax.text(8,2.65,'Layer 1: Z₁');ax.text(8,4,'Medium 2: Z₀')
for x,y0,y1,label,col in [(2,0,2,'First echo: r₀₁',BLUE),(5,0,3.3,'Second echo: t₀₁ r₁₂ t₁₀',ORANGE)]:
    ax.annotate('',xy=(x,y1),xytext=(x,y0),arrowprops={'arrowstyle':'->','color':col,'lw':2})
    ax.annotate('',xy=(x+.55,y0),xytext=(x+.55,y1),arrowprops={'arrowstyle':'->','color':col,'lw':2})
    ax.text(x-.2,4.85,label,color=col,ha='center')
ax.annotate('',xy=(.2,2),xytext=(.2,0),arrowprops={'arrowstyle':'<->'});ax.text(-.1,1,'d',ha='right')
ax.annotate('',xy=(.2,3.3),xytext=(.2,2),arrowprops={'arrowstyle':'<->'});ax.text(-.1,2.65,'L',ha='right')
ax.set(xlim=(-.5,11.5),ylim=(5.1,-.8));ax.axis('off');save(fig,'12_echo_paths')


# Added figures support the chapter-order and figure-placement review.
from matplotlib.patches import Circle, Arc
fig,axes=plt.subplots(1,3,figsize=(13,4.1),constrained_layout=True)
for x0 in np.arange(-1.5,2,.7):axes[0].plot([x0,x0],[-1.5,1.5],color=BLUE,lw=2)
axes[0].annotate('',xy=(1.7,0),xytext=(-1.7,0),arrowprops={'arrowstyle':'->','lw':2,'color':ORANGE})
axes[0].set_title('Plane wavefronts')
for radius in [.5,1,1.5]:axes[1].add_patch(Circle((0,0),radius,fill=False,ec=BLUE,lw=2))
axes[1].plot(0,0,'o',color=ORANGE);axes[1].set_title('Spherical wavefronts\n(cross-section)')
for ax in axes[:2]:ax.set(xlim=(-1.9,1.9),ylim=(-1.8,1.8),aspect='equal');ax.axis('off')
r=np.linspace(1,4,301)
axes[2].plot(r,1/r,lw=2,color=BLUE,label='Pressure: r₀/r')
axes[2].plot(r,1/r**2,lw=2,color=TEAL,label='Intensity: (r₀/r)²')
axes[2].set(xlabel='Distance r/r₀',ylabel='Relative to value at r₀',title='Lossless geometric spreading')
axes[2].grid(alpha=.2);axes[2].legend(fontsize=11)
save(fig,'10_spreading')

fig,ax=plt.subplots(figsize=(12,4.8),constrained_layout=True)
ax.axvspan(-4,0,color='#dfedf0');ax.axvspan(0,4,color='#f1e9df');ax.axvline(0,color='black',lw=2)
rp=(1.38-1.63)/(1.38+1.63);tp=1+rp;R=rp**2;T=1-R
ax.text(-2,3.1,'Medium 1: Z₁ = 1.63 MRayl',ha='center',weight='bold')
ax.text(2,3.1,'Medium 2: Z₂ = 1.38 MRayl',ha='center',weight='bold')
for start,end,y,col,label in [(-3.5,-.3,2.2,BLUE,'Incident pressure: +1'),(-.3,-3.5,.8,ORANGE,f'Reflected pressure: {rp:+.4f}'),(.3,3.5,1.8,TEAL,f'Transmitted pressure: {tp:.4f}')]:
 ax.annotate('',xy=(end,y),xytext=(start,y),arrowprops={'arrowstyle':'->','color':col,'lw':3})
 ax.text((start+end)/2,y+.2,label,ha='center',color=col)
ax.text(-2,-.1,f'Reflected intensity: {100*R:.3f}%',ha='center')
ax.text(2,-.1,f'Transmitted intensity: {100*T:.3f}%',ha='center')
ax.text(0,-.8,'Arrow direction = propagation direction; pressure sign = phase relative to incident wave.',ha='center',fontsize=13)
ax.set(xlim=(-4,4),ylim=(-1,3.7));ax.axis('off');save(fig,'10_interface_sign')

fig,axes=plt.subplots(1,3,figsize=(12,4.4),constrained_layout=True)
for ax,degrees in zip(axes,[0,60,90]):
 rad=np.deg2rad(degrees)
 ax.add_patch(Rectangle((-.3,2.2),.6,.22,color=BLUE));ax.text(0,2.65,'Probe',ha='center')
 ax.plot([0,0],[0,2.15],color='gray',ls=':')
 ax.annotate('',xy=(1.8*np.sin(rad),1.8*np.cos(rad)),xytext=(0,0),arrowprops={'arrowstyle':'->','lw':3,'color':ORANGE})
 if degrees>0:
  ax.add_patch(Arc((0,0),1.1,1.1,theta1=90-degrees,theta2=90,color='black'))
  ax.text(.3,.65,f'{degrees}°',fontsize=13)
 else:ax.text(.15,.7,'0°',fontsize=13)
 ax.text(1.8*np.sin(rad)+.1,1.8*np.cos(rad),'v',color=ORANGE)
 if degrees==60:
  ax.annotate('',xy=(0,1.8*np.cos(rad)),xytext=(0,0),arrowprops={'arrowstyle':'->','lw':3,'color':TEAL})
  ax.plot([0,1.8*np.sin(rad)],[1.8*np.cos(rad)]*2,color=TEAL,ls='--')
 ax.text(.6,-.55,f'v toward probe = {np.cos(rad):.2f}v',ha='center',fontsize=13)
 ax.set(xlim=(-.6,2.3),ylim=(-.8,2.9),aspect='equal');ax.axis('off')
save(fig,'11_doppler_angle')

ftrue=2*5e6*.4*np.cos(np.pi/3)/1540;prf=2000;falias=ftrue-prf
continuous=np.linspace(0,.0035,4001);samples=np.arange(0,.003501,1/prf)
assert np.allclose(np.exp(2j*np.pi*ftrue*samples),np.exp(2j*np.pi*falias*samples))
fig,axes=plt.subplots(2,1,figsize=(11,5.2),constrained_layout=True,sharex=True)
for ax,component,name in zip(axes,[np.real,np.imag],['Real part (I)','Imaginary part (Q)']):
 ax.plot(continuous*1000,component(np.exp(2j*np.pi*ftrue*continuous)),lw=1.6,color=BLUE,label=f'True shift: +{ftrue:.1f} Hz')
 ax.plot(continuous*1000,component(np.exp(2j*np.pi*falias*continuous)),lw=1.6,ls='--',color=ORANGE,label=f'Alias: {falias:.1f} Hz')
 ax.plot(samples*1000,component(np.exp(2j*np.pi*ftrue*samples)),'ko',ms=5,label='Samples (PRF = 2000 Hz)')
 ax.set(ylabel=name,ylim=(-1.2,1.2));ax.grid(alpha=.2)
axes[0].legend(ncol=3,fontsize=10,loc='upper center',bbox_to_anchor=(.5,1.35));axes[1].set_xlabel('Time across repeated pulses (ms)')
save(fig,'11_doppler_alias')

fig,axes=plt.subplots(1,2,figsize=(12,4.8),constrained_layout=True)
for ax in axes:
 ax.axhspan(0,45,color='#f1e9df');ax.set(xlim=(-23,23),ylim=(45,-8),aspect='equal',xlabel='Lateral position (mm)',ylabel='Depth (mm)')
axes[0].add_patch(Rectangle((-18,-3),36,3,color=BLUE))
for start in np.linspace(-16,16,9):axes[0].plot([start,start],[0,40],color=TEAL,lw=1.3)
axes[0].set_title('Linear scan: translated beam lines')
axes[1].add_patch(Rectangle((-3,-3),6,3,color=BLUE))
for angle in np.linspace(-.5,.5,9):axes[1].plot([0,43*np.sin(angle)],[0,43*np.cos(angle)],color=TEAL,lw=1.3)
axes[1].set_title('Sector scan: steered beam directions')
save(fig,'12_scan_geometry')

c_echo=1.54;f_echo=5;t_echo=np.arange(30,50,.005)
arrivals=2*np.array([30.,30.5])/c_echo
fig,axes=plt.subplots(2,1,figsize=(11,5.5),constrained_layout=True,sharex=True)
for ax,tau in zip(axes,[.4,1.]):
 rf_echo=np.zeros_like(t_echo)
 for arrival in arrivals:
  dt=t_echo-arrival
  rf_echo+=np.exp(-4*np.log(2)*(dt/tau)**2)*np.cos(2*np.pi*f_echo*dt)
 env_echo=abs(hilbert(rf_echo))
 ax.plot(t_echo*c_echo/2,rf_echo,color='gray',lw=1,label='Signed RF')
 ax.plot(t_echo*c_echo/2,env_echo,color=BLUE,lw=2,label='Envelope')
 for z in [30,30.5]:ax.axvline(z,color=ORANGE,ls='--',alpha=.7)
 ax.set(title=f'Gaussian envelope FWHM τ = {tau:.1f} µs; same 0.50 mm reflector separation',ylabel='Relative pressure',ylim=(-2.1,2.1),xlim=(28.5,32))
 ax.grid(alpha=.2)
axes[0].legend(loc='upper left',fontsize=11);axes[1].set_xlabel('Displayed depth ct/2 (mm)')
save(fig,'12_pulse_overlap')


# Qualitative pulse-echo sketch used before the wave and impedance equations.
fig,ax=plt.subplots(figsize=(8,6.4),constrained_layout=True)
ax.add_patch(Rectangle((1.1,.4),3.7,3.0,facecolor='#dfedf0',edgecolor='none'))
ax.add_patch(Rectangle((4.8,.4),2.7,3.0,facecolor='#f1e9df',edgecolor='none'))
ax.plot([4.8,4.8],[.4,3.4],color='black',lw=2)
ax.add_patch(Rectangle((0,1.1),1.1,1.5,facecolor=BLUE,edgecolor='none'))
ax.text(.55,1.85,'Probe',ha='center',va='center',color='white',fontsize=17)
ax.text(2.95,3.05,'Tissue 1',ha='center',fontsize=18)
ax.text(6.15,3.05,'Tissue 2',ha='center',fontsize=18)
for start,end,y,col in [(1.25,4.65,2.35,BLUE),(4.65,1.25,1.35,ORANGE),(4.95,7.25,2.35,TEAL)]:
 ax.annotate('',xy=(end,y),xytext=(start,y),arrowprops={'arrowstyle':'->','lw':3,'color':col})
ax.text(2.95,2.55,'Sound pulse',ha='center',color=BLUE,fontsize=18)
ax.text(2.95,.85,'Returning echo',ha='center',color=ORANGE,fontsize=18)
ax.text(6.15,1.95,'Some sound\ncontinues',ha='center',va='top',color=TEAL,fontsize=16)
ax.annotate('Change in impedance',xy=(4.8,.45),xytext=(4.8,-.35),ha='center',fontsize=17,
 arrowprops={'arrowstyle':'->','color':'black'})
ax.text(3.75,-1.2,'Echo time includes the trip\nto the boundary and back.',ha='center',va='center',fontsize=18)
ax.set(xlim=(-.15,7.65),ylim=(-1.7,3.6));ax.axis('off')
save(fig,'10_ultrasound_intro')
print('Wrote 14 original ultrasound figures.')
