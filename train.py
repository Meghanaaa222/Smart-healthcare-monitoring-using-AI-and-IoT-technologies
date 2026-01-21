import pandas as pd
import numpy as np
from pandas import DataFrame
from sklearn.impute import SimpleImputer
from imblearn.over_sampling import SMOTE
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
import joblib


df = pd.read_csv('data01.csv')

print(df.info())
print(df.describe())
print(df.isnull().sum())


df.fillna(value=np.nan,inplace=True)
si = SimpleImputer(missing_values = np.nan, strategy ='mean')
si.fit(df)
data = DataFrame(si.transform(df),columns=df.columns)

print(data.isnull().sum())

data['outcome'] = data['outcome'].astype(int)
plt.title("Hospital Mortality class")
sns.countplot(data=data,x="outcome")
plt.show()

data = data[['age','gender','heart rate','temperature','SP O2','outcome']]
print('Before smote:', data['outcome'].value_counts())


y = data['outcome']
X = data[['age','gender','heart rate','temperature','SP O2']]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=101)
# Combine X_test and y_test into one DataFrame
test_data = pd.concat([X_test, y_test], axis=1)

# Save the DataFrame to a CSV file
test_data.to_csv('test_data.csv', index=False)

# Initialize SMOTE
smote = SMOTE(random_state=42)

# Now you can use X_train_resampled and y_train_resampled for training your model

# Print shape before SMOTE
print("Shape before SMOTE:", X_train.shape, y_train.shape)

# Plot class distribution before SMOTE
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.title('Class Distribution Before SMOTE')
sns.countplot(x=y_train)
plt.xlabel('Class')
plt.ylabel('Frequency')

# Apply SMOTE to generate synthetic samples
X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)

# Print shape after SMOTE
print("Shape after SMOTE:", X_train_resampled.shape, y_train_resampled.shape)

# Plot class distribution after SMOTE
plt.subplot(1, 2, 2)
plt.title('Class Distribution After SMOTE')
sns.countplot(x=y_train_resampled)
plt.xlabel('Class')
plt.ylabel('Frequency')

plt.tight_layout()
plt.show()


from catboost import CatBoostClassifier
clf = CatBoostClassifier(eval_metric='Accuracy',
                            loss_function='MultiClass',
                            depth=4,
                            iterations=500,
                            l2_leaf_reg=1,
                            learning_rate=0.1,
                            cat_features=None)
clf.fit(X_train_resampled, y_train_resampled,silent=True)
y_pred = clf.predict(X_test)

from sklearn.metrics import classification_report,confusion_matrix
print(classification_report(y_test,y_pred))
print('\n')
print(confusion_matrix(y_test,y_pred))

# Plot confusion matrix
plt.figure(figsize=(6, 6))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False)
plt.title('Confusion Matrix')
plt.xlabel('Predicted Labels')
plt.ylabel('True Labels')
plt.show()


joblib.dump(clf, 'catboost_model.pkl')