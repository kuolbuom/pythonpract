## link to instructions

https://melaniewalsh.github.io/Intro-Cultural-Analytics/02-Python/03-Anatomy-Python-Script.html

## pyton results

the head of the DataFrame:    year_of_arrival               flag  ...  voyage_id                                            sources
0             1520                NaN  ...      42987  [u'AGI,Patronato 175, r.9<><p><em>AG!</em> (Se...
1             1525  Portugal / Brazil  ...      46473  [u'ANTT,CC,Parte II, maco 131, doc 54<><i>Inst...
2             1526    Spain / Uruguay  ...      11297  [u'Pike,60-1,172<>Pike, Ruth, <i>Enterprise</i...
3             1526    Spain / Uruguay  ...      11298  [u'Pike,60-1,172<>Pike, Ruth, <i>Enterprise</i...
4             1526                NaN  ...      42631  [u'Chaunus, 3: 162-63<><p>Chaunus, <em>xxxxxx<...

[5 rows x 14 columns]

the first 10 rows of the DataFrame:    year_of_arrival               flag  ...  voyage_id                                            sources0             1520                NaN  ...      42987  [u'AGI,Patronato 175, r.9<><p><em>AG!</em> (Se...
1             1525  Portugal / Brazil  ...      46473  [u'ANTT,CC,Parte II, maco 131, doc 54<><i>Inst...
2             1526    Spain / Uruguay  ...      11297  [u'Pike,60-1,172<>Pike, Ruth, <i>Enterprise</i...
3             1526    Spain / Uruguay  ...      11298  [u'Pike,60-1,172<>Pike, Ruth, <i>Enterprise</i...
4             1526                NaN  ...      42631  [u'Chaunus, 3: 162-63<><p>Chaunus, <em>xxxxxx<...
5             1526                NaN  ...      42679  [u'Chaunus, 3: 162-63<><p>Chaunus, <em>xxxxxx<...
6             1526  Portugal / Brazil  ...      46474  [u'ANTT,CC,Parte II, maco 131, doc 54<><i>Inst...
7             1527    Spain / Uruguay  ...      99027  [u'SuedBadillo,57,75,76<><p>SuedBadillo, <em>x...
8             1532  Portugal / Brazil  ...      11293  [u'Ryder,66<>Ryder, A. F. C., <i>Benin</i><i> ...
9             1532                NaN  ...      28994  [u'Tanodi, 321-22<>Tanodi, Aurelio, <i>Documen...

[10 rows x 14 columns]

see the shape: (20741, 14)
see the data types: year_of_arrival        int64
flag                     str
place_of_purchase        str
place_of_landing         str
percent_women        float64
percent_children     float64
percent_men          float64
total_embarked       float64
total_disembarked    float64
resistance_label         str
vessel_name              str
captain's_name           str
voyage_id              int64
sources                  str
dtype: object

see the column names: Index(['year_of_arrival', 'flag', 'place_of_purchase', 'place_of_landing',
       'percent_women', 'percent_children', 'percent_men', 'total_embarked',
       'total_disembarked', 'resistance_label', 'vessel_name',
       'captain's_name', 'voyage_id', 'sources'],
      dtype='str')

      
see the summary statistics:         year_of_arrival           flag  ...      voyage_id                                            sources
count      20741.000000          19583  ...   20741.000000                                              20741
unique              NaN              8  ...            NaN                                              13754
top                 NaN  Great Britain  ...            NaN  [u'mettas,I<>Mettas, Jean,  <i>R\xe9pertoire d...
freq                NaN          10536  ...            NaN                                               1134
mean        1752.014850            NaN  ...   42783.741671                                                NaN
std           59.702189            NaN  ...   32401.785320                                                NaN
min         1520.000000            NaN  ...     112.000000                                                NaN
25%         1724.000000            NaN  ...   17862.000000                                                NaN
50%         1765.000000            NaN  ...   31916.000000                                                NaN
75%         1792.000000            NaN  ...   78283.000000                                                NaN
max         1866.000000            NaN  ...  900206.000000                                                NaN

[11 rows x 14 columns]


percentWomen): 2894
enslaved Women): 2894
missing values in percent_women column: percent_women
True     17847
False     2894
Name: count, dtype: int64


count of non-null values in each column: year_of_arrival      1.000000
flag                 0.944169
place_of_purchase    0.996239
place_of_landing     1.000000
percent_women        0.139530
percent_children     0.141121
percent_men          0.139530
total_embarked       0.999084
total_disembarked    0.998939
resistance_label     0.017935
vessel_name          1.000000
captain's_name       0.935153
voyage_id            1.000000
sources              1.000000
dtype: float64


C:\Users\Student\Desktop\pythonpract\pandas-basics-part2.py:157: Pandas4Warning: 'str' is not supported as a fill value for float64 dtype. In a future version, calling fillna with an incompatible value will raise. Explicitly cast to a common dtype before filling.
  print(slave_voyages_df['percent_women'].fillna('no gender information recorded'))
0        no gender information recorded
1        no gender information recorded
2        no gender information recorded
3        no gender information recorded
4        no gender information recorded
                      ...              
20736    no gender information recorded
20737    no gender information recorded
20738    no gender information recorded
20739    no gender information recorded
20740    no gender information recorded
Name: percent_women, Length: 20741, dtype: object


renaming the flag column:    year_of_arrival national_affiliation  ...  voyage_id                                            sources
0             1520                  NaN  ...      42987  [u'AGI,Patronato 175, r.9<><p><em>AG!</em> (Se...

[1 rows x 14 columns]


after renaming:    year_of_arrival flag  place_of_purchase  ... captain's_name  voyage_id                                            sources0             1520  NaN  Portuguese Guinea  ...            NaN      42987  [u'AGI,Patronato 175, r.9<><p><em>AG!</em> (Se...

[1 rows x 14 columns]


after reassignment:    year_of_arrival national_affiliation  ...  voyage_id                                            sources
0             1520                  NaN  ...      42987  [u'AGI,Patronato 175, r.9<><p><em>AG!</em> (Se...

[1 rows x 14 columns]


after dropping columns: Index(['year_of_arrival', 'national_affiliation', 'place_of_purchase',
       'place_of_landing', 'percent_women', 'percent_children', 'percent_men',
       'total_embarked', 'total_disembarked', 'resistance_label',
       'vessel_name', 'captain's_name', 'voyage_id'],
      dtype='str')
after adding columns:    year_of_arrival national_affiliation  place_of_purchase place_of_landing  ... captain's_name  voyage_id  total_women  total_men
0             1520                  NaN  Portuguese Guinea         San Juan  ...            NaN      42987          NaN        NaN

[1 rows x 15 columns]


sorted by percent_women:        year_of_arrival national_affiliation                                  place_of_purchase  ...  voyage_id  total_women  total_men
19042             1819      Spain / Uruguay                                             Luanda  ...      14378     82.00000    0.00000
4269              1715               France  Senegambia and offshore Atlantic, port unspeci...  ...      31883     89.69640   10.90920
1741              1659          Netherlands                                              Bonny  ...      21566    141.37500   53.62500
19047             1819      Spain / Uruguay                          Africa., port unspecified  ...      14868    127.14362   50.85638
18950             1818      Spain / Uruguay                          Africa., port unspecified  ...      14857     47.85495    0.00000
...                ...                  ...                                                ...  ...        ...          ...        ...
20736             1864      Spain / Uruguay                          Africa., port unspecified  ...      46554          NaN        NaN
20737             1865      Spain / Uruguay                          Africa., port unspecified  ...       4394          NaN        NaN
20738             1865                  NaN                          Africa., port unspecified  ...       4395          NaN        NaN
20739             1865                  NaN                                        Congo River  ...       5052          NaN        NaN
20740             1866                  NaN                          Africa., port unspecified  ...       4998          NaN        NaN

[20741 rows x 15 columns]


top 30 voyages with enslaved women:        year_of_arrival national_affiliation                                  place_of_purchase  ...  voyage_id  total_women  total_men
19042             1819      Spain / Uruguay                                             Luanda  ...      14378     82.00000    0.00000
4269              1715               France  Senegambia and offshore Atlantic, port unspeci...  ...      31883     89.69640   10.90920
1741              1659          Netherlands                                              Bonny  ...      21566    141.37500   53.62500
19047             1819      Spain / Uruguay                          Africa., port unspecified  ...      14868    127.14362   50.85638
18950             1818      Spain / Uruguay                          Africa., port unspecified  ...      14857     47.85495    0.00000
19037             1819      Spain / Uruguay                                             Ambriz  ...      14372    112.26784   51.73216
4894              1721               France                                              Benin  ...      33087     46.77993   11.69481
4150              1714        Great Britain                                            Calabar  ...      75489    240.00120  119.99880
6259              1734          Netherlands                                            Jacquin  ...      10278    475.99680  174.99756
1823              1664        Great Britain                                        New Calabar  ...       9558    157.82514   63.13054
1799              1663        Great Britain                                              Ardra  ...       9552    241.20791  131.79209
15471             1792        Great Britain                                            Calabar  ...      18138    129.29200   59.59600
1824              1664        Great Britain  Bight of Biafra and Gulf of Guinea Islands, po...  ...       9559    171.74508   60.61701
5049              1723        Great Britain                                            Cabinda  ...      76460    128.92341   18.27291
2151              1677        Great Britain                                            Calabar  ...       9980    139.75704   72.04005
17618             1804      Spain / Uruguay                          Africa., port unspecified  ...      96099    101.33280   50.66720
19040             1819      Spain / Uruguay                                             Luanda  ...      14375    136.22019   82.77981
2318              1681        Great Britain                       Gold Coast, port unspecified  ...       9918    248.19200  120.48000
4364              1716               France                                              Goree  ...      31886    254.92275  156.07725
5259              1725               France  Senegambia and offshore Atlantic, port unspeci...  ...      32873    128.84130   69.99930
4773              1720               France                                            Formosa  ...      33119    131.59505   27.80165
2591              1686        Great Britain                                        New Calabar  ...       9838    161.95152   65.65530
2182              1678        Great Britain                                            Calabar  ...       9987    132.55194   76.36092
5543              1727        Great Britain                          Africa., port unspecified  ...      92352     97.30840   63.69160
2540              1685        Great Britain                                  Cape Coast Castle  ...       9669    185.74270  124.25730
4736              1719               France                          Africa., port unspecified  ...      30111     30.95248   12.38120
2327              1681        Great Britain                                        New Calabar  ...       9927    137.41592   78.52272
2377              1682        Great Britain                                            Calabar  ...       9898     96.56156   53.64440
2376              1682        Great Britain                                            Calabar  ...       9896     85.69616   42.84808
1833              1664        Great Britain                                            Calabar  ...       9584    162.76622   72.02146

[30 rows x 15 columns]


sorted total_women: 6259     475.996800
18822    316.640164
2264     311.833480
6163     303.000180
3129     301.764000
            ...    
20736           NaN
20737           NaN
20738           NaN
20739           NaN
20740           NaN
Name: total_women, Length: 20741, dtype: float64
Average percent_women: 0.27419760653973735
Maximum percent_women: 1.0


Voyages with maximum percent_women:        year_of_arrival national_affiliation place_of_purchase place_of_landing  ... captain's_name  voyage_id  total_women  total_men
19042             1819      Spain / Uruguay            Luanda           Havana  ...         Estepa      14378         82.0        0.0

[1 rows x 15 columns]


Maximum total_women: 475.99679999999995
Grouped by national affiliation or flag: <pandas.api.typing.DataFrameGroupBy object at 0x000001D5B9B2DBE0>
Count of voyages by national affiliation:                       year_of_arrival  place_of_purchase  place_of_landing  ...  voyage_id  total_women  total_men
national_affiliation                                                        ...                                   
Denmark / Baltic                  290                290               290  ...        290          119        119
France                           3381               3377              3381  ...       3381          708        708
Great Britain                   10536              10530             10536  ...      10536         1123       1123
Netherlands                      1389               1341              1389  ...       1389          200        200
Other                               4                  4                 4  ...          4            0          0
Portugal / Brazil                1009               1009              1009  ...       1009           42         42
Spain / Uruguay                  1528               1524              1528  ...       1528          468        468
U.S.A.                           1446               1436              1446  ...       1446          223        223

[8 rows x 14 columns]


Count of recorded percent_women by national affiliation: national_affiliation
Denmark / Baltic      119
France                708
Great Britain        1123
Netherlands           200
Other                   0
Portugal / Brazil      42
Spain / Uruguay       468
U.S.A.                223
Name: percent_women, dtype: int64
Count of recorded percent_women by national affiliation: national_affiliation
Denmark / Baltic      119
France                708
Great Britain        1123
Netherlands           200
Other                   0
Portugal / Brazil      42
Spain / Uruguay       468
U.S.A.                223
Name: percent_women, dtype: int64
Data type of year_of_arrival: int64
year_of_arrival
1520    0.0
1525    0.0
1526    0.0
1527    0.0
1532    0.0
       ... 
1862    0.0
1863    0.0
1864    0.0
1865    0.0
1866    0.0
Name: total_women, Length: 330, dtype: float64
Total enslaved women by year: Axes(0.125,0.11;0.775x0.77)
Total enslaved women by year with title: Axes(0.125,0.11;0.775x0.77)
Total men by year: Axes(0.125,0.11;0.775x0.77)
Total men by year: Axes(0.125,0.11;0.775x0.77)
Total embarked by year: Axes(0.125,0.11;0.775x0.77)
Save plot: None
Prevent labels from getting cut off: None
Save plot: None
