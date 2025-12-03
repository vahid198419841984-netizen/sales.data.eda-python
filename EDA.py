import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_excel('data.xlsx',sheet_name='CATEGORI')
print(df.head())
print(df.info())
print(df.describe())
print(df.columns.to_list())

print(df.isna().sum())

df.dropna(subset=['Name','Sales','Profit','Job'],inplace=True)

for col in df.columns:
    print('\n ستونهای واقعی :')
    print(f"{col}")

df['Sales']=pd.to_numeric(df['Sales'],errors='coerce')
df['Profit']=pd.to_numeric(df['Profit'],errors='coerce')

#یا جواب میانگین ،همه مقادیر ستونها را که نان است را قرار بده
for col_name in df.columns:
    if df[col_name].dtype !='object' and df[col_name].isnull().any():
        df[col_name]=df[col_name].fillna(df[col_name].mean())
#ساخت ستون جدید (مثل Profit_Ratio)
df['Profit_Ratio']=(df['Profit']/df['Sales']*100)
#تحلیل گروهی با GroupBy
job_stats=df.groupby('Job')['Sales'].agg(['mean','max','min','count'])
print('\n آمارکلی فروش براساس شغلشان :')
print(job_stats)

Q1=df['Sales'].quantile(0.25)
Q3=df['Sales'].quantile(0.75)
IQR=Q3-Q1
outlier=df[(df['Sales']<Q1-1.5*IQR)|(df['Sales']>Q3+1.5*IQR)]
print('\n داده های پرت فروش :')
print(outlier)

#تعیین سطح حقوق
df['seles_level']=pd.cut(
    df['Sales'],
    bins=[0,250000,400000,600000],
    labels=['low','medium','high']
)

corr=df.corr(numeric_only=True)
print('\n ماتریس همبستگی :')
print(corr)


#عالی! این کد به درستی ماتریس همبستگی را به صورت گرافیکی نمایش می‌دهد.
#نمودار heatmap ماتریس همبستگی
plt.figure(figsize=(6,5))
plt.imshow(corr,interpolation='nearest')
plt.colorbar()
plt.xticks(range(len(corr.columns)),corr.columns)
plt.yticks(range(len(corr.columns)),corr.columns)
plt.title('Matrix correlation')
plt.show()

#نمودار باکس پلات موثرترین روش برای تشخیص داده های پرت است اگر این مقدار فروش خارج از محدوده کیو1 و کیو 3 باشد ،پرت است
#نمودار باکس پلات داده های پرت
plt.figure(figsize=(6,5))
plt.boxplot(df['Sales'])
plt.ylabel('Sales Amount') #می‌توانید محور Y را نیز برچسب بزنید:
plt.title('sales boxplot')
plt.show()

#نمودار scatter فروش و سود 
#نمودار اسکاتر ،نوع رابطه را نشان میدهد مثلا رابطه فروش با سود 
#یعنی اگر فروش بالا باشد سود هم افزایش می یابد و اگر فروش پایین باشه سود هم کاهش میابد 
#در نتیجه هر چه نقاط منظمتر و نزدیکتر به یک خط باشه رابطه قوی دارند به اصطلاح correlation strenght
plt.figure(figsize=(6,5))
plt.scatter(df['Sales'],df['Profit'])
plt.title('sales&profit')
plt.xlabel('Sales')
plt.ylabel('Profit')
plt.show()

#گزارش نهایی
report={
    'Total rows':len(df),
    'Total columns':len(df.columns),
    'Average sales':df['Sales'].mean(),
    'Average profit':df['Profit'].mean(),
    'missing values':df.isna().sum(),
#خط پایین میاد از ستون شغل ،شغلهای تکراری را میشماره و با دستور idxmax شغلی که بیشترین تکرار را کرده برمیگرداند
    'most common job':df['Job'].value_counts().idxmax() 
}
print('\n :گزارش نهایی ')
print(report)

#ذخیره خروجی ها
df.to_excel('cleaned_data.xlsx',index=False)
job_stats.to_csv('job_stats.csv')
outlier.to_csv('outlier.csv')

print('\n cleaned_data.xlsx-job_stats.csv-outlier.csv فایلهای خروجی ذخیره شدند:')