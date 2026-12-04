import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, SplineTransformer, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import train_test_split, KFold, cross_val_predict
X=['minute_to_station','land_space','frontage_length','frontal_road_width','building_land_ratio','floor_land_ratio']
C=['land_shape','frontal_road_direction','frontal_road_kind']; Y='price_per_tsubo'
def prep():
    return ColumnTransformer([('num',make_pipeline(SplineTransformer(n_knots=4,degree=2),StandardScaler()),X),('cat',OneHotEncoder(handle_unknown='ignore'),C)],sparse_threshold=0)
def ridge(): return make_pipeline(prep(),Ridge(alpha=10))
def run(train,test,out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    tr,te=map(pd.read_csv,[train,test]); names=['Amount','Log / relative','Spline scale','Forest scale','Quantile']; levels=[.85,.9,.95]; ratios=[.2,.3,.4]; seeds=range(10)
    groups=pd.cut(te[X[0]],[-np.inf,23,30,60,np.inf],labels=['<=23','23-30','30-60','>60']); rows=[]; flags={}; group_rows=[]; scale_rows=[]
    for ratio in ratios:
        for seed in seeds:
            a,b=train_test_split(tr,test_size=ratio,random_state=seed); z=np.log(a[Y]); oof=cross_val_predict(ridge(),a,z,cv=KFold(5,shuffle=True,random_state=seed)); e=np.log(np.maximum(abs(z-oof),.01)); m=ridge().fit(a,z); s=ridge().fit(a,e); f=make_pipeline(prep(),RandomForestRegressor(n_estimators=80,min_samples_leaf=12,random_state=seed,n_jobs=1)).fit(a,e); q=make_pipeline(prep(),GradientBoostingRegressor(loss='quantile',alpha=.1,n_estimators=100,max_depth=2,random_state=seed)).fit(a,z)
            def scores(d):
                y=np.log(d[Y].to_numpy()); p=m.predict(d); r=p-y
                return np.array([np.exp(p)-np.exp(y),r,r/np.maximum(np.exp(s.predict(d)),.01),r/np.maximum(np.exp(f.predict(d)),.01),q.predict(d)-y])
            cal,ts=scores(b),scores(te)
            for j in [1,2,3]:
                means=[np.mean(abs(ts[j,groups==g])) for g in groups.cat.categories]; scale_rows.append((names[j],max(means)/min(means)))
            for level in levels:
                k=int(np.ceil((len(b)+1)*level)); threshold=np.sort(cal,axis=1)[:,k-1] if k<=len(b) else np.full(5,np.inf); fl=ts>threshold[:,None]; flags[ratio,seed,level]=fl
                for j,n in enumerate(names):
                    rows.append((ratio,seed,level,n,1-fl[j].mean()))
                    for g in groups.cat.categories:
                        mask=groups==g
                        if mask.sum()>=10: group_rows.append((level,n,str(g),1-fl[j,mask].mean()))
    df=pd.DataFrame(rows,columns=['ratio','seed','level','method','coverage']); gd=pd.DataFrame(group_rows,columns=['level','method','group','coverage']); sd=pd.DataFrame(scale_rows,columns=['method','spread']); summary=df.groupby(['level','method']).coverage.agg(['mean','min','max']); print(summary.round(4).to_string()); print('RATIOS',df[df.level==.9].groupby(['ratio','method']).coverage.mean().unstack().round(4).to_string()); print('GROUPS',gd[gd.level==.9].groupby(['method','group']).coverage.mean().unstack().round(4).to_string()); print('SCALE',sd.groupby('method').spread.median().round(3).to_string())
    stack=np.stack([v for k,v in flags.items() if k[2]==.9]); freq=stack.mean(axis=0); print('FREQ',[(n,int((v>=.5).sum()),int((v>=.8).sum())) for n,v in zip(names,freq)])
    def jac(a,b): return (a&b).sum()/(a|b).sum() if (a|b).any() else np.nan
    mat=np.array([[np.nanmean([jac(v[i],v[j]) for v in stack]) for j in range(5)] for i in range(5)]); print('JACCARD',np.round(mat,3)); print('WITHIN',[(n,round(np.nanmean([jac(stack[a,i],stack[b,i]) for a in range(len(stack)) for b in range(a)]),3)) for i,n in enumerate(names)])
    fig,ax=plt.subplots(figsize=(8,4))
    for n in names:
        d=summary.xs(n,level='method'); ax.plot(d.index*100,d['mean']*100,marker='o',label=n); ax.fill_between(d.index.to_numpy()*100,d['min'].to_numpy()*100,d['max'].to_numpy()*100,alpha=.08)
    ax.plot([85,95],[85,95],'k--'); ax.set(xlabel='Target marginal coverage (%)',ylabel='Test observed coverage (%)'); ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(out/'19-coverage.svg'); plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,4)); gd[gd.level==.9].groupby(['group','method']).coverage.mean().unstack().reindex(['<=23','23-30','30-60','>60']).mul(100).plot.bar(ax=ax); ax.set(xlabel='Station time (minutes)',ylabel='Mean observed coverage (%)'); ax.legend(fontsize=7); fig.tight_layout(); fig.savefig(out/'20-group-coverage.svg'); plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,5)); im=ax.imshow(mat,vmin=0,vmax=1); ax.set_xticks(range(5),names,rotation=40,ha='right'); ax.set_yticks(range(5),names); fig.colorbar(im,ax=ax,label='Mean Jaccard'); fig.tight_layout(); fig.savefig(out/'21-stability.svg'); plt.close(fig)
    return te,stack,names
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--train',required=True); p.add_argument('--test',required=True); p.add_argument('--out',required=True); a=p.parse_args(); run(a.train,a.test,a.out)
