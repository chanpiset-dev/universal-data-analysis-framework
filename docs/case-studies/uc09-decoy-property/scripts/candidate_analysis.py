import argparse
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from robustness import run, X, Y, plt

def compare(te,stack,names,out):
    freq=stack.mean(axis=0); stable=(freq[1]>=.8)&(freq[4]>=.8)
    print('stable count',stable.sum(),'other',(~stable).sum())
    rows=[]
    for c in [Y]+X:
        a=te.loc[stable,c]; b=te.loc[~stable,c]
        delta=2*(rankdata(np.r_[a,b])[:len(a)].sum()-len(a)*(len(a)+1)/2)/(len(a)*len(b))-1
        rows.append((c,float(delta)))
    print('effects',rows)
    if stable.sum()>=5:
        m=make_pipeline(StandardScaler(),LogisticRegression(C=.1,max_iter=1000)); m.fit(te[X],stable)
        print('regularized descriptive coefficients',list(zip(X,m[-1].coef_[0])))
    fig,ax=plt.subplots(figsize=(8,4)); ax.barh([r[0] for r in rows],[r[1] for r in rows]); ax.set(xlabel='Cliff delta (stable minus other)',xlim=(-1,1)); ax.axvline(0,color='black'); fig.tight_layout(); fig.savefig(Path(out)/'22-candidate-effects.svg'); plt.close(fig)
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--train',required=True); p.add_argument('--test',required=True); p.add_argument('--out',required=True); a=p.parse_args(); compare(*run(a.train,a.test,a.out),a.out)
