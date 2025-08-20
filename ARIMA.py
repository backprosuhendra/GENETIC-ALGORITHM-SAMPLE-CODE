import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.stattools import adfuller

df = pd.read_excel("fakultas_numerik.xlsx")
# df["month"] = pd.to_datetime(df["Month"], format="%m-%y")
# df.set_index("month", inplace=True)
print(df.to_string())
plt.plot(df["Mahasiswa"])
plt.title("penerimaan mahasiswa baru")
plt.xlabel("tahun")
plt.ylabel("total mahasiswa baru")
plt.show()
adf_test = adfuller(df["Mahasiswa"])

# Output the results
print("ADF Statistic: %f" % adf_test[0])
print("p-value: %f" % adf_test[1])
