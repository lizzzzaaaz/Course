import pandas as pd

from Course.preprocessor import Preprocessor

df = pd.read_csv(r'C:\Users\Елизавета\Downloads\BikeData.csv')

preprocessor=Preprocessor(df)
preprocessor.add_hours_interval_features()
print(preprocessor.means())
preprocessor.del_corr_features()
#print(preprocessor.figure_temperature())
preprocessor.encode_catigorical_features()
print(preprocessor.get_df().head())
print(df)

