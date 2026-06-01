import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import BernoulliNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data = pd.DataFrame({
    'text':['win money now','hello friend','claim prize','how are you'],
    'label':[1,0,1,0]
})

X_train, X_test, y_train, y_test = train_test_split(
    data['text'], data['label'], test_size=0.3, random_state=42
)

vectorizer = CountVectorizer(binary=True)
X_train = vectorizer.fit_transform(X_train)
X_test = vectorizer.transform(X_test)

model = BernoulliNB()
model.fit(X_train, y_train)
pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, pred))
