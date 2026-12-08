import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.preprocessing import LabelEncoder

data = pd.DataFrame({
    'Outlook': ['Sunny','Sunny','Overcast','Rain','Rain','Rain',
                'Overcast','Sunny','Sunny','Rain','Sunny','Overcast',
                'Overcast','Rain'],

    'Temperature': ['Hot','Hot','Hot','Mild','Cool','Cool',
                    'Cool','Mild','Cool','Mild','Mild','Mild',
                    'Hot','Mild'],

    'Humidity': ['High','High','High','High','Normal','Normal',
                 'Normal','High','Normal','Normal','Normal','High',
                 'Normal','High'],

    'Wind': ['Weak','Strong','Weak','Weak','Weak','Strong',
             'Strong','Weak','Weak','Weak','Strong','Strong',
             'Weak','Strong'],

    'Play': ['No','No','Yes','Yes','Yes','No',
             'Yes','No','Yes','Yes','Yes','Yes',
             'Yes','No']
})

X = pd.get_dummies(data.drop(columns='Play'))
y = LabelEncoder().fit_transform(data['Play'])

model = DecisionTreeClassifier(criterion='entropy', random_state=42)

model.fit(X, y)

print("Decision Tree trained using entropy (ID3 criterion).")
print("Training accuracy:", round(model.score(X, y), 2))
print("\nTree structure:")
print(export_text(model, feature_names=list(X.columns)))