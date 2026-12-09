🌦️ Weather Data Analyzer

A simple, interactive, menu-driven Weather Data Analyzer built using Python. This program allows users to record daily weather observations, analyze temperature and rainfall data, classify temperatures, and generate detailed weather summaries.

📌 Features
Add Weather Observations: Record daily temperature (°C) and rainfall (mm).
Sample Data: Load predefined sample weather data for quick testing.
View Observations: Display all recorded weather data in a structured table.
Temperature Classification: Automatically classify temperatures into:
Cold: Below 20°C
Moderate: 20°C to 32°C
Hot: Above 32°C
Weather Summary: Calculate:
Average temperature
Highest and lowest temperatures
Total rainfall
Average rainfall
Highest rainfall
Number of days with rainfall greater than 5 mm
Temperature Comparison: Compare each day's temperature with the overall average.
Clear Data: Remove all recorded observations.
Input Validation: Handle invalid inputs and prevent negative rainfall values.
🛠️ Technologies Used
Python 3
Lists and Dictionaries
Functions
Loops and Conditional Statements
Exception Handling
Built-in Functions (sum(), min(), max(), enumerate())
📂 Project Structure
text
Weather-Data-Analyzer/
│
├── weather_analyzer.py
└── README.md

🚀 Getting Started
1. Clone the Repository
bash
git clone https://github.com/sreyaseemusib2005-beep/weather-data-analyzer.git

2. Navigate to the Project Directory
bash
cd Weather-Data-Analyzer

3. Run the Program
bash
python weather_analyzer.py

💻 Program Menu
text
--- Weather Data Analyzer ---
1. Add daily weather observations
2. Load sample weather data (replaces current data)
3. View all observations
4. View weather summary & comparison
5. Clear all observations
6. Exit

Choose an option (1-6):

📊 Sample Weather Data

The program includes predefined sample observations:

Day	Temperature (°C)	Rainfall (mm)	Category
1	18.5	0.0	Cold
2	24.0	4.5	Moderate
3	34.2	0.0	Hot
4	29.8	12.0	Moderate
5	21.0	2.0	Moderate
📈 Example Analysis

After loading the sample data, the program calculates weather statistics such as:

Total days recorded: 5
Average temperature: 25.50°C
Highest temperature: 34.2°C
Lowest temperature: 18.5°C
Total rainfall: 18.5 mm
Average rainfall: 3.70 mm
Highest rainfall: 12.0 mm
Days with rainfall greater than 5 mm: 1
🎯 Learning Objectives

This project demonstrates practical applications of fundamental Python programming concepts:

Writing reusable functions
Working with lists and dictionaries
Performing mathematical calculations
Implementing input validation
Using loops and conditional logic
Handling exceptions
Organizing a menu-driven application
🔮 Future Improvements
Save weather observations to CSV or JSON files.
Generate temperature and rainfall graphs using Matplotlib.
Allow users to customize rainfall thresholds.
Add date-based weather records.
Export weather summaries to reports.
👨‍💻 Author

Your Name

GitHub: Your GitHub Profile

📜 License

This project is open-source and available for educational and learning purposes. You are welcome to explore, modify, and improve it.

⭐ If you find this project useful, consider giving the repository a star!
