

#ilk 50 deq sual cavab ve kicik izah

#recordingin 2 hissesinde 28-axira kimi nezeri bax





houses=pd.read_excel("houses_day.xlsx")
#print(houses.describe())
# print(houses.shape)


print(houses['Floor'].isnull().sum())
# houses['DistanceToMetro_km'].fillna(houses['DistanceToMetro_km'].median(), inplace=True) #inplace true referenceda deyisir inplace false(yeni defalut hali onda original usutunde deyisir)
# houses.to_excel("houses_day.xlsx",index=False)
# print(houses['DistanceToMetro_km'].median())


# houses.dropna(subset=['District'],inplace=True)
# houses.to_excel("houses_day.xlsx",index=False)


# houses['Floor']=pd.to_numeric(houses['Floor'],errors='coerce')
# houses.to_excel("houses_day.xlsx",index=False)




# houses.replace("?",np.nan,inplace=True)
# houses.to_excel("houses_day.xlsx",index=False)


# houses.drop_duplicates(inplace=True)
# houses.to_excel("houses_day.xlsx",index=False)


# avg_by_district=houses.groupby(['District'])['Price_AZN'].mean().round(2)
# print(avg_by_district)
#
# houses['price_vs_mean']=((houses['Price_AZN']/houses['District'].map(avg_by_district))-1)*100
# houses.to_excel("houses_day.xlsx",index=False)

# 🔹 5️⃣ houses['price_vs_mean'] = ...
#
# Bu hesablanmış faiz fərqini yeni sütun kimi əlavə edir.
# Bu sütun hər sətir üçün belə görünür:
#
# +25%   → orta qiymətdən baha
# -15%   → orta qiymətdən ucuz



from ydata_profiling import ProfileReport
report = ProfileReport(houses,title="Houses Day Report",explorative=True)
report.to_file("houses_day.html")


# houses DataFrame-i avtomatik analiz edir,
#
# nəticəni “Houses Day Report” adlı HTML faylına yazır,
#
# bu faylı açanda interaktiv, vizual analiz hesabatı görürsən.



