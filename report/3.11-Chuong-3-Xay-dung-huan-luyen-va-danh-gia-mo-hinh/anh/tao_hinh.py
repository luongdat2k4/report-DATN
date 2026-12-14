"""Tạo 8 hình chương 3. Kết quả/loss là dữ liệu tổng hợp, không phải thực nghiệm.
Chạy: python tao_hinh.py (cần numpy, matplotlib, pillow).
"""
from pathlib import Path
import json
import re
import html
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Patch
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
    'axes.titlesize': 12, 'axes.labelsize': 11, 'figure.facecolor': 'white',
    'axes.spines.top': False, 'axes.spines.right': False,
    'svg.fonttype': 'none', 'savefig.dpi': 300})
INK, BLUE, TEAL, ORANGE = '#203449', '#386a98', '#267e81', '#bd713b'
features = json.loads((ROOT/'nguon/natural-earth-110m.geojson').read_text(encoding='utf8'))['features']

def save(fig, name, synthetic=False):
    if synthetic:
        fig.text(.98, .015, 'Dữ liệu giả lập',
                 ha='right', color='#777777', fontsize=8)
    fig.savefig(ROOT/(name+'.png'), facecolor='white')
    fig.savefig(ROOT/(name+'.svg'), facecolor='white')
    plt.close(fig)

def box(ax, x, y, w, h, text, color='#eaf1f7', edge=BLUE, size=11):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.018,rounding_size=0.02',
                              facecolor=color,edgecolor=edge,linewidth=1.3))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=size,color=INK,linespacing=1.6)

def arrow(ax, a, b, color=BLUE, dashed=False):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',color=color,lw=1.5,
                linestyle='--' if dashed else '-', mutation_scale=14))

def workflow():
    fig, ax = plt.subplots(figsize=(14,4.8)); ax.set(xlim=(0,14),ylim=(.8,6.2)); ax.axis('off')
    stages=['ERA5','Tiền xử lý','Chia tập\nTạo mẫu','U-Net / Att. U-Net\nSwin / ConvLSTM','Huấn luyện','Đánh giá','Xuất mô hình']
    for i,label in enumerate(stages):
        x=.1+i*2
        box(ax,x,4.4,1.72,1.45,label,size=10 if i!=3 else 9)
        if i<6: arrow(ax,(x+1.75,5.13),(x+1.98,5.13))
    for x,txt in [(0.3,'X₀₀ , X₀₆'),(3.7,'Mô hình → ΔX'),(7.1,'X₁₂ = X₀₆ + ΔX'),(10.5,'X₀₆ , X₁₂ → X₁₈')]:
        box(ax,x,2.1,2.9,1.05,txt,color='#eaf5f3',edge=TEAL)
        if x<10: arrow(ax,(x+2.93,2.62),(x+3.36,2.62),TEAL)
    arrow(ax,(7.1,4.35),(5.15,3.2),TEAL,True)
    ax.text(7,1.2,'12 × 6 h → 72 h',ha='center',color=TEAL,fontsize=12)
    fig.subplots_adjust(top=.98,bottom=.02,left=.03,right=.97)
    save(fig,'3.1')

def polygons(feature):
    g=feature['geometry']
    return [g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []

def coast(ax, fill=False, highlight=False):
    for f in features:
        vn=f['properties'].get('ADM0_A3')=='VNM'
        for poly in polygons(f):
            p=np.asarray(poly[0]);
            if p[:,0].max()<85 or p[:,0].min()>135 or p[:,1].max()<-5 or p[:,1].min()>40: continue
            if fill: ax.fill(p[:,0],p[:,1],color=TEAL if vn and highlight else '#e8e8e3',zorder=2)
            ax.plot(p[:,0],p[:,1],color=INK if vn else '#6c7378',lw=.85 if vn else .5,zorder=4)

def domain():
    fig=plt.figure(figsize=(9,8)); ax=fig.add_axes([.09,.09,.85,.87]); ax.set_facecolor('#f0f6fa')
    coast(ax,True,True)
    for lon in np.arange(90,131,2): ax.plot([lon,lon],[0,35],color=BLUE,alpha=.14,lw=.5,zorder=3)
    for lat in np.arange(0,36,2): ax.plot([90,130],[lat,lat],color=BLUE,alpha=.14,lw=.5,zorder=3)
    ax.add_patch(Rectangle((90,0),40,35,fill=False,edgecolor=BLUE,lw=2,zorder=5))
    ax.set(xlim=(87,133),ylim=(-2,38),aspect='equal',xlabel='Kinh độ (°Đ)',ylabel='Vĩ độ (°B)')
    ax.set_xticks(np.arange(90,131,10)); ax.set_yticks(np.arange(0,36,5))
    ax.text(102,18,'VIỆT NAM',color=TEAL,weight='bold',rotation=65,fontsize=10,zorder=7)
    ax.text(116,14,'Biển Đông',color=BLUE,fontsize=12,style='italic')
    for x,y,t in [(112,16.5,'QĐ. Hoàng Sa'),(114,10,'QĐ. Trường Sa')]:
        ax.scatter(x,y,s=18,facecolor=TEAL,edgecolor='white',zorder=7); ax.text(x+.7,y+.4,t,fontsize=8,color=TEAL,zorder=7)
    ax.legend(handles=[Patch(facecolor='none',edgecolor=BLUE,label='Miền tính toán'),Patch(facecolor=TEAL,label='Vùng đánh giá: Việt Nam')],loc='lower left',fontsize=9)
    ax.text(129,33.5,'0,25° · 141 × 161',ha='right',fontsize=11,color=INK,
            bbox=dict(facecolor='white',edgecolor='none',alpha=.9,pad=5),zorder=8)
    save(fig,'3.2')

def unet():
    fig,ax=plt.subplots(figsize=(14,6)); ax.axis('off'); ax.set(xlim=(0,14),ylim=(1.35,7.3))
    ys=[6,4.6,3.2,1.8]
    dims=['144 × 168','72 × 84','36 × 42','18 × 21']; ch=[32,64,128,256]
    for i,y in enumerate(ys):
        box(ax,2.2,y,2.4,.8,f'{ch[i]} kênh\n{dims[i]}',size=11)
        if i<3:
            box(ax,9.5,y,2.4,.8,f'{ch[i]} kênh\n{dims[i]}',color='#eaf5f3',edge=TEAL)
            arrow(ax,(4.65,y+.4),(9.45,y+.4),TEAL,True)
            if i==0: ax.text(7.05,y+.52,'Skip connection',ha='center',fontsize=10,color=TEAL)
            arrow(ax,(3.4,y-.04),(3.4,ys[i+1]+.85));
            if i<2: arrow(ax,(10.7,ys[i+1]+.85),(10.7,y-.04),TEAL)
    arrow(ax,(4.65,2.2),(10.7,2.2),TEAL); arrow(ax,(10.7,2.2),(10.7,3.15),TEAL)
    box(ax,.05,6,1.65,.8,'Đầu vào 20 kênh\n141 × 161',size=9); arrow(ax,(1.72,6.4),(2.15,6.4))
    ax.text(.8,5.35,'Đệm lưới\n144 × 168',ha='center',fontsize=9,color=BLUE)
    box(ax,12.4,6,1.5,.8,'ΔX: 7 kênh\n141 × 161',size=9); arrow(ax,(11.95,6.4),(12.35,6.4),TEAL)
    ax.text(13.15,5.35,'Conv 1 × 1\nCắt lưới',ha='center',fontsize=9,color=TEAL)
    ax.text(1.45,3.9,'Hạ mẫu\n× 1/2',ha='center',fontsize=10,color=BLUE)
    ax.text(12.65,3.9,'Nâng mẫu\n× 2',ha='center',fontsize=10,color=TEAL)
    fig.subplots_adjust(top=.98,left=.02,right=.98,bottom=.03)
    save(fig,'3.3')

lon=np.linspace(90,130,161); lat=np.linspace(0,35,141); X,Y=np.meshgrid(lon,lat)
def reference(h):
    return (30-.48*Y+1.6*np.sin((X-98)/6)+1.1*np.cos(Y/5+h/24)
            -4*np.exp(-((X-104)**2/9+(Y-24)**2/26))
            +1.8*np.exp(-((X-117+h/60)**2/15+(Y-15)**2/20)))

def prediction(h,k):
    err=(.48+h/95)*(.8*np.sin((X-94)/4+k*.65)*np.cos(Y/7)+.5*np.cos((X+Y)/7-k))
    return reference(h)+err

def field(ax,z,error=False):
    levels=np.linspace(-3,3,25) if error else np.linspace(8,34,27)
    im=ax.contourf(X,Y,z,levels=levels,cmap='RdBu_r' if error else 'Spectral_r',extend='both')
    coast(ax); ax.set(xlim=(90,130),ylim=(0,35),aspect='equal')
    ax.set_xticks([90,100,110,120,130],['90°Đ','100°Đ','110°Đ','120°Đ','130°Đ'])
    ax.set_yticks([0,10,20,30],['0°','10°B','20°B','30°B']); ax.tick_params(labelsize=8)
    return im

def results(name,slug,k,conv=False):
    rows,cols=(3,3) if conv else (2,3)
    fig,axes=plt.subplots(rows,cols,figsize=(12.7,10.5 if conv else 8.5))
    for r in range(rows):
        for c in range(cols):
            h=[24,48,72][c] if conv else [24,72][r]
            typ=r if conv else c
            ref=reference(h); pred=prediction(h,k)
            im=field(axes[r,c],[ref,pred,pred-ref][typ],typ==2)
            labels=['ERA5',name,'Sai số']
            if r==0: axes[r,c].set_title(f'+{h} h' if conv else labels[c],fontsize=12,pad=12)
            if c==0: axes[r,c].text(-.23,.5,labels[r] if conv else f'+{h} h',
                transform=axes[r,c].transAxes,ha='center',va='center',rotation=90,fontsize=12,color=INK)
            if typ==2: err_im=im
            else: temp_im=im
    fig.subplots_adjust(left=.085,right=.97,top=.93,bottom=.17,hspace=.19,wspace=.26)
    cb1=fig.colorbar(temp_im,cax=fig.add_axes([.14,.085,.45,.017]),orientation='horizontal',ticks=[8,12,16,20,24,28,32,34]); cb1.set_label('Nhiệt độ 2 m (°C)',fontsize=10)
    cb2=fig.colorbar(err_im,cax=fig.add_axes([.69,.085,.23,.017]),orientation='horizontal',ticks=[-3,-1.5,0,1.5,3]); cb2.set_label('Sai số (°C)',fontsize=10)
    save(fig,slug,True)

def losses():
    fig,axs=plt.subplots(1,3,figsize=(14,4.8),gridspec_kw={'width_ratios':[1.5,1,1.2]})
    rng=np.random.default_rng(2026); e=np.arange(1,41); f=np.arange(1,11)
    train=.67*np.exp(-e/9)+.095+rng.normal(0,.006,40)
    val=.65*np.exp(-e/8)+.14+rng.normal(0,.007,40)
    for ax,x,tr,va,head in [(axs[0],e,train,val,'(a) Học một bước · 6 giờ'),
            (axs[1],f,.19*np.exp(-f/3)+.13+rng.normal(0,.004,10),.2*np.exp(-f/3)+.17+rng.normal(0,.006,10),'(b) Tinh chỉnh ba bước')]:
        ax.plot(x,tr,color=BLUE,lw=2,label='Train'); ax.plot(x,va,color=ORANGE,lw=2,ls='--',label='Validation')
        ax.set(title=head.replace('(a) ','').replace('(b) ',''),xlabel='Epoch',ylabel='MSE chuẩn hóa')
        ax.grid(alpha=.2); ax.legend(frameon=False,fontsize=9); ax.set_ylim(0,.85 if ax==axs[0] else .4)
    score=np.array([.48,.44,.41,.395,.38,.37,.365,.372,.378,.381]); best=np.argmin(score)
    axs[2].plot(f,score,'o-',color=TEAL,lw=1.8,ms=4)
    axs[2].scatter(f[best],score[best],s=100,facecolor='white',edgecolor=ORANGE,lw=2,zorder=5)
    axs[2].annotate('Checkpoint',(f[best],score[best]),xytext=(3.5,.445),fontsize=9,ha='center',arrowprops={'arrowstyle':'->','color':ORANGE})
    axs[2].set(title='Validation · 12 bước',xlabel='Epoch',ylabel='MSE chuẩn hóa',ylim=(.34,.51)); axs[2].grid(alpha=.2)
    fig.subplots_adjust(top=.87,bottom=.18,left=.065,right=.97,wspace=.38)
    save(fig,'3.8',True)

if __name__=='__main__':
    workflow(); domain(); unet()
    for k,(name,slug) in enumerate([
        ('U-Net','3.4'),
        ('Attention U-Net','3.5'),
        ('Swin U-Net','3.6'),
        ('ConvLSTM','3.7')]):
        results(name,slug,k,conv=k==3)
    losses()
    captions=[]
    for document in sorted(ROOT.parent.glob('*.md')):
        captions.extend(re.findall(r'\*\*Tên hình:\*\* (.+)', document.read_text(encoding='utf8')))
    slugs=[
        '3.1',
        '3.2',
        '3.3',
        '3.4',
        '3.5',
        '3.6',
        '3.7',
        '3.8']
    assert len(captions)==len(slugs)==8
    notes=('BỘ HÌNH MINH HỌA CHƯƠNG 3\n\n'
        'Định dạng: PNG 300 dpi để chèn báo cáo; SVG để chỉnh sửa/phóng lớn.\n'
        'Tên tệp theo chương: 3.1 đến 3.8, theo thứ tự hình xuất hiện trong chương 3.\n'
        'Ba hình đầu là sơ đồ/bản đồ theo mô tả tài liệu. Năm hình còn lại\n'
        'dùng dữ liệu tổng hợp: KHÔNG phải ERA5, đầu ra mạng hoặc log huấn luyện thật.\n'
        'Seed tạo ảnh không phải seed huấn luyện; chưa có checkpoint thực tế.\n'
        'Các sai khác giữa bốn hình không thể hiện thứ hạng chất lượng mô hình.\n'
        'Thay hình giả lập bằng dữ liệu gốc trước khi công bố kết quả thực nghiệm.\n\n'
        'Nguồn bản đồ: Natural Earth 1:110m, public domain.\n'
        'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_countries.geojson\n'
        'Đường bờ khái quát; ký hiệu quần đảo không mô tả phạm vi hành chính/đánh giá.\n\n'
        'Tái tạo: cài numpy matplotlib pillow, sau đó chạy python tao_hinh.py.\n\n')
    notes+='\n\n'.join(f'Hình 3.{i+1}. {c}\n   {s}.png\n   {s}.svg' for i,(c,s) in enumerate(zip(captions,slugs)))
    (ROOT/'HUONG-DAN.txt').write_text(notes+'\n',encoding='utf8')
    gallery=''.join(f'<figure><figcaption>Hình 3.{i+1}. {html.escape(c)}</figcaption><a href="{s}.png"><img src="{s}.png" loading="lazy"></a><p><a href="{s}.png">PNG 300 dpi</a> · <a href="{s}.svg">SVG</a></p></figure>' for i,(c,s) in enumerate(zip(captions,slugs)))
    (ROOT/'xem-hinh.html').write_text('<!doctype html><html lang="vi"><meta charset="utf-8"><title>Hình minh họa chương 3</title><style>body{font:16px Arial,sans-serif;background:#f0f3f6;color:#203449;max-width:1200px;margin:40px auto;padding:0 24px}figure{background:white;margin:30px 0;padding:24px;border:1px solid #d5dce3;border-radius:8px}figcaption{font-weight:bold;margin-bottom:20px}img{width:100%;height:auto}a{color:#386a98}.note{padding:18px;background:#fff1df;line-height:1.6}</style><h1>Hình minh họa chương 3</h1><p class="note">Bộ hình tạm để duyệt bố cục. Bốn hình kết quả và đồ thị loss dùng dữ liệu giả lập, không phải kết quả thực nghiệm.</p>'+gallery+'</html>',encoding='utf8')
    print('Created 8 PNG figures (300 dpi), 8 SVG files, guide and gallery.')
