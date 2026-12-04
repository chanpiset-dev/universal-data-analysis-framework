import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.preprocessing import StandardScaler, SplineTransformer, OneHotEncoder, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, cross_val_predict
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
X=['minute_to_station','land_space','frontage_length','frontal_road_width','building_land_ratio','floor_land_ratio']
C=['land_shape','frontal_road_direction','frontal_road_kind']
Y='price_per_tsubo'
def run(train,test,out):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    tr,te=map(pd.read_csv,[train,test]); y=tr[Y].to_numpy(); cv=KFold(5,shuffle=True,random_state=42)
    results=[]; preds={}
    for name,nonlin,log,interaction in [('Linear',[],False,False),('Station spline',X[:1],False,False),('All spline',X,False,False),('Log linear',[],True,False),('Log station spline',X[:1],True,False),('Log all spline',X,True,False),('Log interactions',[],True,True)]:
        parts=[('cat',OneHotEncoder(handle_unknown='ignore'),C)]
        linear=[c for c in X if c not in nonlin]
        if linear: parts.append(('linear',StandardScaler(),linear))
        if nonlin: parts.append(('spline',make_pipeline(SplineTransformer(n_knots=4,degree=2),StandardScaler()),nonlin))
        if interaction: parts.append(('interactions',make_pipeline(StandardScaler(),PolynomialFeatures(degree=2,interaction_only=True,include_bias=False),StandardScaler()),X))
        m=make_pipeline(ColumnTransformer(parts,sparse_threshold=0),Ridge(alpha=10))
        if log: m=TransformedTargetRegressor(regressor=m,func=np.log,inverse_func=np.exp)
        p=cross_val_predict(m,tr[X+C],y,cv=cv); preds[name]=p
        results.append([name,mean_absolute_error(y,p),mean_squared_error(y,p)**.5,r2_score(y,p),int((p<=0).sum())])
    tab=pd.DataFrame(results,columns=['model','MAE','RMSE','R2','nonpositive']); print(tab.to_string(index=False)); best=tab.loc[tab.MAE.idxmin(),'model']; r=y-preds[best]; print('best',best,'mean residual',r.mean(),'median',np.median(r),'negative',sum(r<0))
    fig,ax=plt.subplots(figsize=(8,4)); ax.barh(tab.model,tab.MAE/1e4); ax.set_xlabel('OOF MAE (10,000 original price units)'); fig.tight_layout(); fig.savefig(out/'15-model-comparison.svg'); plt.close(fig)
    for c in [X[0],X[4],X[5]]:
        groups=pd.DataFrame({'x':tr[c],'r':r}).groupby(pd.qcut(tr[c],4,duplicates='drop'),observed=True).r.agg(['size','mean','median',lambda s:abs(s).mean()]); print(c,groups.to_string())
    edges=np.array([-np.inf,-200000,-100000,0,100000,200000,np.inf]); counts=np.histogram(r,bins=edges)[0]; print('residual counts',counts)
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--train',required=True); p.add_argument('--test',required=True); p.add_argument('--out',required=True); a=p.parse_args(); run(a.train,a.test,a.out)
