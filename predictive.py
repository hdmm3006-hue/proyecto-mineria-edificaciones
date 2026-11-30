"""Complementary supervised experiment: estimate recorded floor counts, not seismic safety."""
from pathlib import Path
import json
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score
from threadpoolctl import threadpool_limits
ROOT=Path(__file__).resolve().parent

def run():
    df=pd.read_csv(ROOT/'data/08_dataset_limpio.csv')
    cols=['ciudad','tipo_edificio','sistema_estructural','antiguedad']
    X=df[cols]; y=df['numero_pisos']
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
    models={'mean_baseline':DummyRegressor(strategy='mean'), 'random_forest':RandomForestRegressor(n_estimators=100,min_samples_leaf=20,random_state=42,n_jobs=1)}
    rows=[]
    preds=pd.DataFrame({'id_edificacion':df.loc[Xte.index,'id_edificacion'],'actual_floors':yte})
    with threadpool_limits(limits=1):
        for name,model in models.items():
            pipe=make_pipeline(ColumnTransformer([('categorical',OneHotEncoder(handle_unknown='ignore'),cols)]),model)
            pipe.fit(Xtr,ytr); p=pipe.predict(Xte)
            preds[name]=p
            rows.append({'model':name,'MAE':float(mean_absolute_error(yte,p)),'RMSE':float(root_mean_squared_error(yte,p)),'R2':float(r2_score(yte,p))})
    out={'target':'numero_pisos','features':cols,'train_rows':len(Xtr),'test_rows':len(Xte),'seed':42,'metrics':rows,'scope':'Internal held-out evaluation of constructed records; not a real-world structural or seismic prediction.'}
    (ROOT/'results/predictive_summary.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    preds.to_csv(ROOT/'results/predictive_test_predictions.csv',index=False)
    print(json.dumps(out,indent=2)); return out
if __name__=='__main__': run()
