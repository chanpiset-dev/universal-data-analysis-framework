import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, SplineTransformer, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split, KFold, cross_val_predict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
X=['minute_to_station','land_space','frontage_length','frontal_road_width','building_land_ratio','floor_land_ratio']
C=['land_shape','frontal_road_direction','frontal_road_kind']; Y='price_per_tsubo'
def prep():
    return ColumnTransformer([('num',make_pipeline(SplineTransformer(n_knots=4,degree=2),StandardScaler()),X),('cat',OneHotEncoder(handle_unknown='ignore'),C)],sparse_threshold=0)
def ridge(): return make_pipeline(prep(),Ridge(alpha=10))
def run(train,test,out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    tr,te=map(pd.read_csv,[train,test]); a,b=train_test_split(tr,test_size=.3,random_state=42)
    z=np.log(a[Y]); cv=KFold(5,shuffle=True,random_state=42); oof=cross_val_predict(ridge(),a,z,cv=cv)
    scale=ridge().fit(a,np.log(np.maximum(abs(z-oof),.01)))
    model=ridge().fit(a,z); quant=make_pipeline(prep(),GradientBoostingRegressor(loss='quantile',alpha=.1,n_estimators=100,max_depth=2,random_state=42)).fit(a,z)
    def scores(d):
        y=np.log(d[Y].to_numpy()); p=model.predict(d); s=np.maximum(np.exp(scale.predict(d)),.01); q=quant.predict(d)
        return np.array([np.exp(p)-np.exp(y),1-np.exp(y-p),p-y,(p-y)/s,q-y])
    cal=scores(b); ts=scores(te); k=int(np.ceil((len(b)+1)*.9)); thresholds=np.sort(cal,axis=1)[:,k-1] if k<=len(b) else np.full(5,np.inf)
    flags=ts>thresholds[:,None]; counts=flags.sum(axis=1)
    names=['Amount','Relative','Log','Scaled log','Calibrated quantile']
    print('sizes',len(a),len(b),len(te),'k',k,'thresholds',thresholds,'counts',counts)
    print('log MAE',np.mean(abs(ts[2])),'bias',-np.mean(ts[2]))
    print('raw quantile flags',sum(ts[4]>0))
    groups=[]
    for name,mask in [('<=23',te[X[0]]<=23),('23-30',(te[X[0]]>23)&(te[X[0]]<=30)),('30-60',(te[X[0]]>30)&(te[X[0]]<=60)),('>60',te[X[0]]>60)]:
        if mask.sum()>=10: groups.append((name,mask.sum(),np.mean(abs(ts[2,mask])),np.mean(abs(ts[3,mask]))))
    print(groups)
    jac=np.array([[np.sum(a&b)/np.sum(a|b) if np.any(a|b) else 1 for b in flags] for a in flags])
    print(jac,'all',flags.all(axis=0).sum())
    fig,ax=plt.subplots(); ax.barh(names,counts); ax.set_xlabel('Candidate count (Test)'); fig.tight_layout(); fig.savefig(out/'16-conditional-counts.svg'); plt.close(fig)
    fig,ax=plt.subplots(); ax.bar([g[0] for g in groups],[g[2] for g in groups]); ax.set_xlabel('Station time (minutes)'); ax.set_ylabel('Mean absolute log residual'); fig.tight_layout(); fig.savefig(out/'17-log-residual.svg'); plt.close(fig)
    fig,ax=plt.subplots(); im=ax.imshow(jac,vmin=0,vmax=1); ax.set_xticks(range(5),names,rotation=45,ha='right'); ax.set_yticks(range(5),names); fig.colorbar(im,ax=ax,label='Jaccard'); fig.tight_layout(); fig.savefig(out/'18-conditional-jaccard.svg'); plt.close(fig)
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--train',required=True); p.add_argument('--test',required=True); p.add_argument('--out',required=True); a=p.parse_args(); run(a.train,a.test,a.out)
