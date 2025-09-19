from sklearn import datasets
import pandas as pd

iris = datasets.load_iris()

# Convert to DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['target'] = iris.target

print("Iris dataset sample:")
print(df.head())
