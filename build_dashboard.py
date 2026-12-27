import pandas as pd,base64,io
from PIL import Image
d=pd.read_csv('data/greendestination.csv');d['y']=d.Attrition=='Yes'
im=Image.open('images/Project_Logo.png');im.thumbnail((400,200));b=io.BytesIO();im.save(b,'PNG')
logo=base64.b64encode(b.getvalue()).decode()
def chart(title,note,g,labels=None):
    r=d.groupby(g,observed=True).y.agg(['sum','count','mean'])
    if labels is None: r=r.sort_values('mean',ascending=False);labels=r.index
    h=f'<section><h2>{title}</h2><p>{note}</p>'
    for l,(s,n,m) in zip(labels,r.values):
        h+=f'<div class="r"><span>{l}</span><i><b class="{"hi" if m>d.y.mean() else ""}" style="width:{m*250:.1f}%"></b></i><em>{m:.1%}<small>{int(s)} of {int(n)}</small></em></div>'
    return h+'</section>'
c=lambda col,bins:pd.cut(d[col],bins)
body=(chart('Age','Leavers have a median age of 32, against 36 for stayers.',c('Age',[17,25,35,45,60]),['18–25','26–35','36–45','46–60'])
+chart('Years at the company','Median tenure is 3 years for leavers and 6 for stayers.',c('YearsAtCompany',[-1,2,5,10,40]),['0–2','3–5','6–10','11 or more'])
+chart('Monthly income','Median income is 3,202 for leavers and 5,204 for stayers.',c('MonthlyIncome',[0,3000,6000,10000,30000]),['Up to 3,000','3,001–6,000','6,001–10,000','Over 10,000'])
+chart('Overtime','Not in the brief, but one of the widest gaps in the data.','OverTime')
+chart('Job role','Sales representatives leave most often.','JobRole'))
css=''':root{--bg:#fff;--fg:#1f3326;--mu:#5d6f63;--tr:#e8f0e6;--g:#3b7545;--hi:#d9473f;color-scheme:light}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#132018;--fg:#eaf3e8;--mu:#a5b8aa;--tr:#24372a;--g:#63bd48;--hi:#ed6058;color-scheme:dark}}
:root[data-theme=dark]{--bg:#132018;--fg:#eaf3e8;--mu:#a5b8aa;--tr:#24372a;--g:#63bd48;--hi:#ed6058;color-scheme:dark}
:root{box-sizing:border-box;padding:env(safe-area-inset-top,0) 0 env(safe-area-inset-bottom,0)}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 "Jost",system-ui,sans-serif}
main{max-width:720px;margin:auto;padding:24px 18px}img{width:180px;max-width:100%;background:#fff;padding:8px;border-radius:6px}
h1{font-size:1.9rem;line-height:1.2}h2{margin:40px 0 2px;color:var(--g)}p{color:var(--mu);margin:4px 0 12px}
.r{display:grid;grid-template-columns:minmax(90px,30%) 1fr 76px;gap:10px;align-items:center;margin:10px 0;font-size:.9rem}
i{background:var(--tr);height:16px}b{display:block;height:100%;background:var(--g)}b.hi{background:var(--hi)}
em{font-style:normal;text-align:right}small{display:block;color:var(--mu)}li{margin:8px 0}'''
html=f'''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>Green Destinations attrition analysis</title>
<meta name="claude:search" content="An HR attrition dashboard for Green Destinations. It shows the attrition rate and how it varies by age, tenure, income, overtime and job role, with bar charts and suggested actions.">
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;600&display=swap" rel="stylesheet"><style>{css}</style><main>
<img alt="Green Destinations" src="data:image/png;base64,{logo}">
<h1>16.1% of surveyed employees have left: 237 of 1,470</h1>
<p>Younger, newer and lower-paid employees leave more often. Red bars are above the 16.1% average.</p>{body}
<h2>Do age, tenure and income each matter?</h2><p>Yes. In a logistic regression using all three together, a one standard deviation increase lowers the odds of leaving by about 24% for age, 24% for tenure and 27% for income.</p>
<p>These three alone predict individuals only modestly (5-fold ROC AUC 0.67), so they should not be used to judge a particular person.</p>
<h2>Suggested actions</h2><ul><li>Strengthen onboarding and check-ins during the first two years.</li><li>Review pay for the lowest income band, especially sales representatives and laboratory technicians.</li><li>Find out where overtime is concentrated and reduce it.</li></ul>
<h2>Limits of this data</h2><p>These are associations, not proof of cause. The file has no dates, so it cannot confirm that attrition has increased over time.</p></main>'''
open('index.html','w').write(html)
