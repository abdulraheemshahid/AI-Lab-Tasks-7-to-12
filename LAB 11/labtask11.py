from pathlib import Path
from shutil import copyfile
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier

folder = Path(__file__).resolve().parent
birds = pd.read_csv(folder.parent / "LAB 10" / "penguins_clean.csv")
sizes = birds.drop(columns="species")
species = birds["species"]

train_sizes, test_sizes, train_names, test_names = train_test_split(
    sizes, species, test_size=0.2, random_state=42, stratify=species
)
tree = DecisionTreeClassifier(max_depth=4, min_samples_leaf=3, random_state=42)
folds = cross_val_score(tree, train_sizes, train_names, cv=5)
print("Five-fold accuracy on training data:", folds.round(3))
print("Mean validation accuracy:", round(folds.mean(), 4))
tree.fit(train_sizes, train_names)
guesses = tree.predict(test_sizes)

print("Training rows:", len(train_sizes))
print("Test rows:", len(test_sizes))
print("Correct guesses:", (guesses == test_names).sum())
print("Test accuracy:", round(accuracy_score(test_names, guesses), 4))
print(classification_report(test_names, guesses, digits=4, zero_division=0))
print("Rows = actual, columns = predicted")
print("Order:", ", ".join(tree.classes_))
print(confusion_matrix(test_names, guesses, labels=tree.classes_))

check = test_sizes.copy()
check["actual"] = test_names
check["predicted"] = guesses
check.to_csv(folder / "test_predictions.csv", index=False)
print("Incorrect predictions:", (guesses != test_names).sum())

saved_file = folder / "model.pkl"
joblib.dump(tree, saved_file)
reopened = joblib.load(saved_file)
print("Same predictions after reload:", (reopened.predict(test_sizes) == guesses).all())
copyfile(saved_file, folder.parent / "LAB 12" / "model.pkl")
