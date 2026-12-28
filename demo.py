import numpy as np
from scipy.stats import chi2_contingency, t
from files import read_csv, write_csv


def groups(rows,field):
    values = [[],[]]
    for r in rows:
        group = r['experience']
        if group not in ['0','1']:
            raise ValueError('Invalid group')
        if r[field] == '':
            continue
        score = int(r[field])
        if not 0 <= score <= (1 if field=='support' else 10):
            raise ValueError('Invalid response')
        values[int(group)].append(score)
    return [np.array(x) for x in values]


def association(values):
    table = np.array([[len(g)-g.sum(),g.sum()] for g in values])
    chi,p,_,expected = chi2_contingency(table,correction=False)
    if expected.min()<5:
        raise ValueError('Sparse table: review exact test')
    return chi,p,np.sqrt(chi/table.sum())


def welch(a,b):
    if min(len(a),len(b))<2:
        raise ValueError('Too few responses')
    x,y = a.var(ddof=1)/len(a), b.var(ddof=1)/len(b)
    if x+y == 0:
        raise ValueError('Zero variance')
    df = (x+y)**2/(x*x/(len(a)-1)+y*y/(len(b)-1))
    diff = b.mean()-a.mean()
    margin = t.ppf(.975,df)*np.sqrt(x+y)
    return diff,diff-margin,diff+margin,2*t.sf(abs(diff)/np.sqrt(x+y),df)


def main():
    rows = read_csv('survey.csv')
    support = groups(rows,'support')
    worry = groups(rows,'worry_score')
    counts = []
    for key,values in [('support',support),('worry_score',worry)]:
        for i,g in enumerate(values):
            total = sum(r['experience']==str(i) for r in rows)
            counts.append([key,i,total,len(g),total-len(g),round(g.mean(),4)])
    write_csv('responses.csv',['item','group','total','valid','missing','mean'],counts)
    chi,p,v = association(support)
    diff,low,high,p2 = welch(*worry)
    write_csv('tests.csv',['measure','estimate','p_value','lower_95','upper_95'],
              [['Pearson chi-square',chi,p,None,None],['Cramer V',v,None,None,None],
               ['Welch mean difference',diff,p2,low,high]])
    print(counts, np.round([v,diff,low,high],3))


if __name__ == '__main__':
    main()
