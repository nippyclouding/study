import pandas as pd

from scipy import stats

df = pd.DataFrame({
    "score": [78, 82, 85, 88, 92],
    "age": [72, 75, 79, 80, 84],
})

tstat = stats.ttest_1samp(df['score'], 82)[0]
pvalue = stats.ttest_1samp(df['score'], 82)[1]

a = 0.05

print(tstat, pvalue)

if (pvalue < a) : 
    print("귀무가설 기각")
else :
    print("대립가설 기각")


ttest, pvalue = stats.ttest_1samp(df['score'], 80, alternative = 'two-sided')

ttest, pvalue = stats.ttest_1samp(df['score'], 80, alternative = 'greater')
# 귀무가설 : 평균 80점 이하, 대립가설 : 평균 80점 초과

ttest, pvalue = stats.ttest_1samp(df['score'], 80, alternative = 'less')
# 귀무가설 : 평균 80점 이상, 대립가설 : 평균 80점 미만