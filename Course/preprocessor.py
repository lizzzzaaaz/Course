import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
class Preprocessor:
    def __init__(self, df:pd.DataFrame):
        self.df=df.copy()
        self.num_features=[col for col in df.columns if df[col].dtype!='object']
        self.cat_features=[col for col in df.columns if col not in self.num_features]


    def means(self):
        return self.df[self.num_features].mean()

    def add_hours_interval_features(self):
        self.df['hours_interval']=self.df['Hour'].apply(lambda x: 0 if 0<=x <=8 else 1)
        self.set_features()
    #Доп задание придумать альтернативу
    def set_features(self):
        self.num_features = [col for col in self.df.columns if self.df[col].dtype != 'object' and col!= 'Hour']
        self.cat_features = [col for col in self.df.columns if col not in self.num_features]

    #Переписать код чтобы было заполнение медианы всех num_features(цикл for)
    def fill_nans_values(self):
        for col in self.df[self.num_features].columns:
            self.df[col] = self.df[col].fillna(self.df[col].median())
        self.set_features()
    #Переписать, сделать через два фора(попарно перебирать колонки)
    '''
    def del_corr_features(self, threshold=0.8):
        corr_matrix=self.df.corr().abs()
        corr_matrix_triu=corr_matrix.where(np.triu(np.ones(corr_matrix.shape)).astype(bool))

        corr_features = []
        for col in corr_matrix_triu.columns:
            if any((corr_matrix_triu[col] > threshold) & (corr_matrix_triu[col] != 1)):
                corr_features.append(col)
        self.df=self.df.drop(columns=corr_features)
        #self.df.drop(columns=corr_features,inplace=True)
        '''

    def del_corr_features(self, threshold=0.5):
        corr_features = set()
        corr_matrix=self.df[self.num_features].corr().abs()
        col = corr_matrix.columns
        for i in range(len(col)):
            for j in range(i + 1, len(col)):
                if corr_matrix.iloc[i, j] > threshold:
                    corr_features.add(col[j])
        self.df = self.df.drop(columns=list(corr_features))
        self.set_features()

    def drop_low_var_features(self,treshold):
        vars=self.df[self.num_features].var()
        drop_features=vars[vars<treshold].index.tolist()
        self.df.drop(columns=drop_features,inplace=True)
        self.set_features()

    def encode_catigorical_features(self):
        for col in self.cat_features:
            if len(self.df[col].unique())<=5:
                self.df=pd.get_dummies(self.df,columns=[col])
            else:
                encode_col=self.df.groupby(col)['Temperature'].mean()
                self.df[col]=self.df[col].apply(lambda x: encode_col.loc[x])

    def get_df(self):
        return self.df
    #исправить вывод
    def __str__(self):
        return str(self.df.head(7))

    #Построить график кориляции по тепловой карте и сохронять его в виде png в папку images
    def figure_temperature(self):
        corr_matrix = self.df[self.num_features].corr().abs()
        corr_matrix_triu = corr_matrix.where(np.triu(np.ones(corr_matrix.shape)).astype(bool))
        plt.figure(figsize=(8, 6))
        sns.heatmap(corr_matrix_triu, annot=True, cmap='YlOrRd', fmt='.2f')
        plt.title('Корреляции')
        plt.savefig(r'C:\Users\Елизавета\PythonProject3\.venv\Lib\site-packages\matplotlib\mpl-data\images\my_plot.png')
        plt.show()


