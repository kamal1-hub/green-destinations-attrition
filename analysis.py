import pandas as pd, numpy as np
from scipy import stats
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
d=pd.read_csv('data/greendestination.csv');d['y']=(d.Attrition=='Yes').astype(int)
print(d.y.sum(),d.y.mean())
def t(c,k):print(c);print(d.groupby(k,observed=True).y.agg(['count','sum','mean']).round(3).to_string())
t('age',pd.cut(d.Age,[17,25,35,45,60]))
t('ten',pd.cut(d.YearsAtCompany,[-1,2,5,10,40]))
t('inc',pd.cut(d.MonthlyIncome,[0,3000,6000,10000,30000]))
for c in ['OverTime','JobRole','Department','MaritalStatus','BusinessTravel']:t(c,c)
for c in ['Age','YearsAtCompany','MonthlyIncome']:
    a,b=d[d.y==1][c],d[d.y==0][c];print(c,a.median(),b.median(),a.mean(),b.mean(),stats.mannwhitneyu(a,b).pvalue)
X=StandardScaler().fit_transform(d[['Age','YearsAtCompany','MonthlyIncome']])
m=LogisticRegression().fit(X,d.y);print(np.exp(m.coef_))
from sklearn.model_selection import cross_val_score
print(cross_val_score(m,X,d.y,cv=5,scoring='roc_auc').mean())
print(d[['Age','YearsAtCompany','MonthlyIncome']].corr().round(2))
