import io
import streamlit as st
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
from calculations import flux, rejection, mass
st.set_page_config(page_title='MembraneLab',layout='wide')
zh=st.sidebar.radio('Language / 语言',['中文','English'])=='中文'
def t(a,b): return a if zh else b
st.title('MembraneLab')
st.caption(t('膜分离科研计算工具 · 初始版本','Membrane separation research toolkit · initial version'))
page=st.sidebar.radio(t('功能','Tools'),[t('膜性能','Performance'),t('统计','Statistics'),t('标准曲线','Calibration'),t('试剂配制','Reagents'),t('绘图与导出','Plot & export')])
if page==t('膜性能','Performance'):
    a=st.number_input(t('膜面积 cm²','Area cm²'),min_value=0.001,value=10.0)
    p=st.number_input(t('净驱动压差 bar（纯水）','Net driving pressure bar (pure water)'),min_value=0.001,value=2.0)
    v=st.number_input(t('透过体积 mL','Permeate volume mL'),min_value=0.,value=10.)
    m=st.number_input(t('收集时间 min','Collection time min'),min_value=0.001,value=15.)
    j=flux(v,a,m); st.metric('Flux (LMH)',f'{j:.4f}'); st.metric('Permeance (LMH/bar)',f'{j/p:.4f}')
    for name in ['Dye / 染料','Salt / 盐']:
        st.subheader(name)
        f=st.number_input('Feed concentration (mg/L)',min_value=0.001,value=100.,key=name+'f')
        c=st.number_input('Permeate concentration (mg/L)',min_value=0.,value=1.,key=name+'c')
        st.metric('Rejection (%)',f'{rejection(f,c):.4f}')
    st.caption(t('盐和染料浓度必须分别测定；混合溶液不能直接用总电导率替代盐浓度。','Measure dye and salt independently; total conductivity is not necessarily salt concentration.'))
elif page==t('统计','Statistics'):
    raw=st.text_area(t('平行数据，以逗号分隔','Replicates, comma separated'),'98.88,98.98,98.78')
    try:
        x=np.array([float(i) for i in raw.split(',')]); assert len(x)>1 and np.isfinite(x).all()
        mean=x.mean(); sd=x.std(ddof=1); half=stats.t.ppf(.975,len(x)-1)*sd/np.sqrt(len(x))
        st.write({'n':len(x),'Mean':mean,'Sample SD':sd,'CV (%)':100*sd/abs(mean) if mean else None,'95% CI':[mean-half,mean+half]})
    except (ValueError,AssertionError): st.error(t('请输入至少两个有效数值','Enter at least two finite numbers'))
elif page==t('标准曲线','Calibration'):
    d=st.data_editor(pd.DataFrame({'Concentration':[0.,2.,4.,6.],'Absorbance':[0.,.2,.4,.6]}),num_rows='dynamic')
    try:
        x=d.Concentration.to_numpy(float); y=d.Absorbance.to_numpy(float); assert len(x)>=3 and np.isfinite(x).all() and np.isfinite(y).all() and np.ptp(x)>0
        r=stats.linregress(x,y); st.write(f'A = {r.slope:.6g} C + {r.intercept:.6g}; R² = {r.rvalue**2:.6f}')
        a=st.number_input('Sample absorbance',value=.3); dilution=st.number_input('Dilution factor',min_value=1.,value=1.)
        if r.slope!=0:
            c=(a-r.intercept)/r.slope; st.metric('Concentration',f'{c*dilution:.6g}')
            if not x.min()<=c<=x.max(): st.warning('Outside calibration range / 超出标定范围')
        fig,ax=plt.subplots(); ax.scatter(x,y); ax.plot(x,r.intercept+r.slope*x); ax.set(xlabel='Concentration',ylabel='Absorbance'); st.pyplot(fig); plt.close(fig)
    except (ValueError,AssertionError,TypeError): st.error('Invalid calibration data / 无效数据')
elif page==t('试剂配制','Reagents'):
    c=st.number_input('Molarity (mol/L)',min_value=0.,value=.01,format='%.4f'); v=st.number_input('Final volume (mL)',min_value=0.,value=5.); mw=st.number_input('Molar mass (g/mol)',min_value=0.,value=351.45)
    st.metric('Mass (g)',f'{mass(c,v,mw):.6f}')
    total=st.number_input('Casting solution total mass (g)',min_value=0.,value=100.); pes=st.number_input('PES wt%',min_value=0.,max_value=100.,value=16.); nmp=st.number_input('NMP wt%',min_value=0.,max_value=100.,value=42.)
    if pes+nmp<=100: st.write({'PES (g)':total*pes/100,'NMP (g)':total*nmp/100,'PEG (g)':total*(100-pes-nmp)/100})
    else: st.error('Mass fractions exceed 100%')
else:
    f=st.file_uploader('CSV / XLSX',type=['csv','xlsx']); d=pd.DataFrame({'Time (min)':[15,30,45,60],'Flux':[10,9,8,7],'Rejection':[99,98,98,97]})
    if f:
        try: d=pd.read_csv(f) if f.name.endswith('.csv') else pd.read_excel(f)
        except Exception: st.error('Cannot read file'); st.stop()
    else: st.caption('Synthetic example / 模拟示例')
    d=st.data_editor(d,num_rows='dynamic'); cols=list(d.select_dtypes(include='number').columns)
    if len(cols)>=2:
        x=st.selectbox('X',cols); y=st.selectbox('Y1',cols,index=1); z=st.selectbox('Y2 (optional)',[None]+cols)
        fig,ax=plt.subplots(); ax.plot(d[x],d[y],'o-'); ax.set(xlabel=x,ylabel=y)
        if z: ax2=ax.twinx(); ax2.plot(d[x],d[z],'s--',color='tab:orange'); ax2.set_ylabel(z)
        fig.tight_layout(); st.pyplot(fig); b=io.BytesIO(); fig.savefig(b,format='png',dpi=300); st.download_button('PNG (300 dpi)',b.getvalue(),'plot.png'); plt.close(fig)
    b=io.BytesIO(); d.to_excel(b,index=False); st.download_button('Excel',b.getvalue(),'data.xlsx')
