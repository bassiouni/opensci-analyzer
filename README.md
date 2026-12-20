# OpenSci Analyzer 🔬📊

**OpenSci Analyzer** is a lightweight, reproducible open-source Python toolkit designed for researchers, students, and independent scientists to perform quick statistical summaries, correlation analysis, and publication-ready visualizations from CSV datasets.

## ✨ Features
- **Automated Descriptive Statistics:** Computes mean, median, standard deviation, min, and max for numerical columns.
- **Correlation Analysis:** Calculates Pearson correlation coefficients and p-values between experimental variables.
- **Publication-Ready Plots:** Generates clean, high-resolution (300 DPI) scatter plots with linear regression trendlines.
- **CLI Support:** Simple command-line interface for reproducible research workflows.

## 🚀 Installation

Clone the repository and install the required dependencies:

```bash
git clone [https://github.com/YOUR-USERNAME/opensci-analyzer.git](https://github.com/YOUR-USERNAME/opensci-analyzer.git)
cd opensci-analyzer
pip install -r requirements.txt
```

## 💻 Usage

Run the analyzer on the included sample dataset:

```bash
python analyzer.py sample_data.csv --x temperature_c --y reaction_rate
```

### Output
- Prints a full statistical summary and Pearson correlation results in the terminal.
- Saves a high-resolution plot (`analysis_plot.png`) in your working directory.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to open an issue or submit a pull request to help improve open-science tooling.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
