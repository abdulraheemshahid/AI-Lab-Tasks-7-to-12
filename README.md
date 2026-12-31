# Artificial Intelligence Lab — Tasks 7 to 12

**Abdul Raheem, Roll No. 041**  
CS4944 / CAI601400

Each folder has a Python program and a Word report with test outputs. Labs 9–12 use the same penguin records and predict the same target, `species`.

| Lab | Practical | Main files |
| --- | --- | --- |
| [7](LAB%2007/) | Campus Helpdesk Assistant | [Python](LAB%2007/labtask7.py) · [Report](LAB%2007/Lab7_Report.docx) |
| [8](LAB%2008/) | Student Campus Guide | [Python](LAB%2008/labtask8.py) · [Report](LAB%2008/Lab8_Report.docx) |
| [9](LAB%2009/) | Load and inspect the CSV | [Python](LAB%2009/labtask9.py) · [Original CSV](LAB%2009/penguins_size.csv) · [Report](LAB%2009/Lab9_Report.docx) |
| [10](LAB%2010/) | Explore and clean the measurements | [Python](LAB%2010/labtask10.py) · [Clean CSV](LAB%2010/penguins_clean.csv) · [Plot](LAB%2010/bill_measurements.png) · [Report](LAB%2010/Lab10_Report.docx) |
| [11](LAB%2011/) | Train and test a decision tree | [Python](LAB%2011/labtask11.py) · [Test predictions](LAB%2011/test_predictions.csv) · [Report](LAB%2011/Lab11_Report.docx) |
| [12](LAB%2012/) | Flask species predictor | [Prompt](LAB%2012/AI_Prompt.txt) · [Flask](LAB%2012/labtask12.py) · [Form](LAB%2012/templates/index.html) · [Report and screenshots](LAB%2012/Lab12_Report.docx) |

## Run the programs

Download and extract the whole repository. Keep the folder names together. Open a terminal in the repository folder. These commands use macOS or Linux with Python 3.12.

Labs 7 and 8 only need Python. Run each program again for another question.

```bash
python3 "LAB 07/labtask7.py"
python3 "LAB 08/labtask8.py"
```

For Labs 9–12, install the packages once in a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r "LAB 12/requirements.txt"
```

On Windows, use `py -3.12 -m venv .venv`, activate with `.venv\Scripts\activate.bat` in Command Prompt, then use `python` in place of `python3`.

To reproduce the full workflow, run these in order.

```bash
python3 "LAB 09/labtask9.py"
python3 "LAB 10/labtask10.py"
python3 "LAB 11/labtask11.py"
python3 "LAB 12/labtask12.py"
```

Lab 10 reads the original CSV from Lab 9 and saves a separate clean file. Lab 11 writes the fitted tree to `model.pkl` and copies the same file to Lab 12. Run Lab 11 again to rebuild both copies from the clean CSV. Only load model files you trust.

## Try the web app

If you have installed the packages, you can also run Lab 12 directly with the included model. Open [http://127.0.0.1:5050](http://127.0.0.1:5050) on the same computer. Select **Bird 1** or **Bird 2**, then press **Predict**. Try a body mass of `-50` to check the error message. Press **Ctrl+C** in the terminal to stop the app.

## Data and references

- R. Ali, *Artificial Intelligence Lab Manual (CS4944)*, 2026 edition, Labs 7–12, pp. 31–48. The two campus maps are fictional practice examples.
- [Palmer Archipelago (Antarctica) penguin data on Kaggle](https://www.kaggle.com/datasets/parulpandey/palmer-archipelago-antarctica-penguin-data). Download the [dataset ZIP](https://www.kaggle.com/api/v1/datasets/download/parulpandey/palmer-archipelago-antarctica-penguin-data) and use `penguins_size.csv`. The raw CSV is already included in Lab 9.
- Kristen Gorman and Palmer Station LTER collected the data. The [Palmer Penguins project](https://allisonhorst.github.io/palmerpenguins/articles/intro.html) documents the CC0 terms. The records can be reused and shared.
- ChatGPT assisted with the Python programs, Flask form, tests and reports. The reports show outputs from the included programs.
