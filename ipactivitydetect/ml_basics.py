import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier


#Load the dataset
df = pd.read_csv("ip_activity.csv")
print(df.head())

#print("\nLabel counts:\n", df['label'].value_counts())
#print(df['label'])

#Encode the input so ml can understand
le = LabelEncoder()
df['label'] = le.fit_transform(df['label'])

#print(df['label']) 

#split the data to be trained and tested
X = df[['port_count', 'avg_time_between_conn', 'is_blacklisted']]
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

#Train and Test
clf = DecisionTreeClassifier(max_depth=4, random_state=42)
clf.fit(X_train, y_train)

#Now let's test on given input or Pradiction on real inputs
def predict_ip_behaviour(port_count, avg_time, blacklisted):
	input_data = [[port_count, avg_time, blacklisted]]
	prediction = clf.predict(input_data)
	return le.inverse_transform(prediction)[0]

print(predict_ip_behaviour(55,1,1))
print(predict_ip_behaviour(3,60,0))
print(predict_ip_behaviour(2,50,0))
 

