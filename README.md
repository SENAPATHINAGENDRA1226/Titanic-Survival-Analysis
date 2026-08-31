# Titanic Survival Analysis 🚢

A comprehensive **Exploratory Data Analysis (EDA)** project on the famous Titanic dataset to identify key factors influencing passenger survival.

---

## 📊 Project Overview

This project performs in-depth analysis of the Titanic dataset using Python data science tools. Through data cleaning, feature engineering, and visualization, we uncover patterns and insights about what factors determined survival rates during the Titanic disaster.

---

## 🎯 Objectives

- **Data Cleaning** - Handle missing values and data inconsistencies
- **Feature Engineering** - Create new features for better analysis
- **Exploratory Analysis** - Identify survival patterns and relationships
- **Data Visualization** - Create clear visual insights
- **Statistical Analysis** - Determine key factors influencing survival

---

## 🔍 Key Insights

1. **Gender Matters** 
   - Female passengers had significantly higher survival rates (~74%)
   - Male passengers had lower survival rates (~19%)
   - Women and children were prioritized in evacuation

2. **Class Influence**
   - First-class passengers had the highest survival rate (~63%)
   - Third-class passengers had the lowest survival rate (~24%)
   - Cabin location and access to lifeboats were critical

3. **Age Factor**
   - Younger passengers had better survival chances
   - Elderly passengers had lower survival rates
   - Children (under 18) were prioritized

4. **Family Size**
   - Traveling with small families improved survival chances
   - Larger families had lower survival rates
   - Traveling alone decreased survival probability

5. **Fare Paid**
   - Higher fares correlated with higher survival rates
   - Fare reflects both class and cabin location advantages

---

## 🛠️ Tools & Libraries Used

- **Python** - Core programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations
- **Matplotlib** - Static data visualization
- **Seaborn** - Statistical visualization (optional)
- **Scikit-learn** - Machine learning utilities (optional)

---

## 📁 Project Structure

```
Titanic-Survival-Analysis/
├── data/
│   ├── titanic.csv              # Titanic dataset
│   └── train.csv                # Training data
├── notebooks/
│   └── analysis.ipynb           # Jupyter notebook with analysis
├── analysis.py                  # Main analysis script
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
└── outputs/
    └── visualizations/          # Generated plots and charts
```

---

## 📥 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/SENAPATHINAGENDRA1226/Titanic-Survival-Analysis.git
   cd Titanic-Survival-Analysis
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Running the Analysis

### Option 1: Run Python Script
```bash
python analysis.py
```

### Option 2: Jupyter Notebook
```bash
jupyter notebook notebooks/analysis.ipynb
```

---

## 📊 Data Dictionary

| Column | Type | Description |
|--------|------|-------------|
| PassengerId | int | Unique passenger identifier |
| Survived | int | Survival status (0=No, 1=Yes) |
| Pclass | int | Ticket class (1=1st, 2=2nd, 3=3rd) |
| Name | str | Passenger name |
| Sex | str | Gender (male/female) |
| Age | float | Age in years |
| SibSp | int | Number of siblings/spouses aboard |
| Parch | int | Number of parents/children aboard |
| Ticket | str | Ticket number |
| Fare | float | Ticket fare in pounds |
| Cabin | str | Cabin number |
| Embarked | str | Port of embarkation |

---

## 🔬 Analysis Sections

### 1. **Data Exploration**
   - Dataset shape and overview
   - Data types and missing values
   - Statistical summaries

### 2. **Data Cleaning**
   - Handling missing values in Age, Cabin, Embarked
   - Removing duplicates
   - Data type conversions

### 3. **Feature Engineering**
   - Create family size feature
   - Extract titles from names
   - Bin age into groups
   - Encode categorical variables

### 4. **Exploratory Visualization**
   - Survival rate distributions
   - Gender vs Survival
   - Class vs Survival
   - Age vs Survival
   - Fare vs Survival
   - Family size patterns

### 5. **Statistical Analysis**
   - Correlation analysis
   - Chi-square tests for categorical variables
   - T-tests for numerical variables

---

## 📈 Key Visualizations

- **Survival Counts** - Bar chart of survival rates
- **Gender Distribution** - Pie chart showing gender split
- **Class Comparison** - Stacked bar chart by class
- **Age Distribution** - Histogram with survival overlay
- **Correlation Heatmap** - Feature relationships
- **Family Size Impact** - Line chart showing survival by family size

---

## 💡 Insights & Conclusions

1. **Survival was not random** - Specific factors strongly influenced outcomes
2. **Gender was the strongest predictor** - Being female dramatically increased survival chances
3. **Socioeconomic status mattered** - Ticket class was a major factor
4. **Age and family structure played roles** - But less significant than gender and class
5. **Evacuation procedures affected outcome** - Access to lifeboats was critical

---

## 🎓 Learning Outcomes

This project demonstrates:
- Data loading and exploration with Pandas
- Data cleaning and preprocessing techniques
- Feature engineering for better insights
- Data visualization best practices
- Statistical analysis methods
- Drawing meaningful conclusions from data

---

## 📚 Dataset Source

The Titanic dataset is publicly available from multiple sources:
- [Kaggle Titanic Dataset](https://www.kaggle.com/c/titanic)
- [OpenML Titanic Dataset](https://www.openml.org/d/40945)

**Original Data:**
- 891 passengers in training set
- 418 passengers in test set
- 12 features per passenger

---

## 🔄 Extending This Project

Potential enhancements:
- Build a predictive model (Logistic Regression, Random Forest, etc.)
- Cross-validation and model evaluation
- Feature importance analysis
- Interactive visualizations with Plotly
- Web dashboard with Streamlit or Dash

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Make your changes
4. Commit (`git commit -m 'Add improvement'`)
5. Push (`git push origin feature/improvement`)
6. Open a Pull Request

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author

**SENAPATHI NAGENDRA**
- GitHub: [@SENAPATHINAGENDRA1226](https://github.com/SENAPATHINAGENDRA1226)

---

## 📞 Support

For questions, issues, or suggestions, please open an issue on the [GitHub repository](https://github.com/SENAPATHINAGENDRA1226/Titanic-Survival-Analysis/issues).

---

## 📖 References

- Kaggle Titanic Competition
- Python Data Science Handbook
- Pandas Documentation
- Matplotlib Documentation

---

**Discover the Story Behind the Data! 📊**
