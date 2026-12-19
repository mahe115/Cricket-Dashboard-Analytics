# 🏏 Cricbuzz LiveStats: Real-Time Cricket Insights & SQL-Based Analytics

A comprehensive cricket analytics dashboard that integrates live data from the Cricbuzz API with advanced SQL database operations.

## 🚀 Quick Start

1. Clone the repository and create a virtual environment:
   ```bash
   git clone https://github.com/mahe115/Cricket-Dashboard-Analytics.git
   cd Cricket-Dashboard-Analytics
   python -m venv .venv
   ```

   Activate on Windows PowerShell: `.\.venv\Scripts\Activate.ps1`.
   On macOS/Linux: `source .venv/bin/activate`.

2. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

3. Configure your RapidAPI key using one of the methods below. SQL analytics and CRUD work without the API key; live scores and player search require a valid Cricbuzz API subscription.

4. Start the app:
   ```bash
   streamlit run app.py
   ```

   Open http://localhost:8501.

## 🎯 Features

- **📺 Live Matches** - Real-time scores and commentary
- **📊 Player Statistics** - Comprehensive batting/bowling stats  
- **🔍 23 SQL Queries** - Beginner to advanced analytics
- **🛠️ CRUD Operations** - Full database management
- **📱 Modern UI** - Responsive dark theme design

## 🏗️ Architecture

- **Frontend:** Streamlit with modern CSS styling
- **Backend:** SQLite database with pandas
- **API:** Cricbuzz RapidAPI integration
- **Analytics:** 23 SQL queries from basic to advanced

## 📊 SQL Query Categories

### 🟢 Beginner (1-8)
- Basic SELECT, WHERE, GROUP BY operations
- Simple aggregations and filtering

### 🟡 Intermediate (9-16)  
- JOINs, subqueries, complex aggregations
- Multi-table analysis

### 🔴 Advanced (17-23)
- Conditional aggregations, joins and statistical calculations
- Performance rankings and trend analysis

## 🛠️ Technical Stack

- **Python 3.9+**
- **Streamlit** - Web framework
- **SQLite** - Database
- **Pandas** - Data manipulation
- **Plotly** - Visualizations  
- **Requests** - API integration

## 📁 Project Structure

```
Cricket-Dashboard-Analytics/
├── app.py                 # Main application
├── requirements.txt       # Dependencies
├── pages/                 # Streamlit pages
│   ├── home.py
│   ├── live_matches.py
│   ├── top_stats.py
│   ├── sql_queries.py
│   └── crud_operations.py
├── utils/                 # Utilities
│   ├── api_config.py      # Environment/Streamlit secret configuration
│   ├── api_utils.py       # API management
│   └── db_connection.py   # Database operations
└── notebooks/             # Testing scripts
    └── data_fetching.py
```

## 🎓 Educational Value

Perfect for learning:
- **SQL** - 23 queries from basic to advanced
- **API Integration** - REST API consumption
- **Database Design** - Normalized cricket schema
- **Web Development** - Modern Streamlit applications
- **Data Analytics** - Sports statistics analysis

## 🏏 Business Applications

- **Sports Media** - Real-time commentary support
- **Fantasy Cricket** - Player analysis and selection
- **Cricket Analytics** - Advanced statistical modeling
- **Education** - SQL learning with real cricket data

## 🔑 API Configuration

Never commit a real RapidAPI key. Obtain a valid key for the Cricbuzz API from your RapidAPI account and configure it using **one** of these approaches:

- **Streamlit secrets (recommended):** Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and fill in your own key locally. On Streamlit Community Cloud, enter the same setting in the app's secrets configuration.
- **Environment variable:** Set `RAPIDAPI_KEY` in your local environment or deployment secret manager before starting Streamlit. The environment variable takes precedence over Streamlit secrets.

The real secrets file is ignored by Git. Do not add it to source control or print the key in logs. Without a key, the live API features display a configuration notice rather than making unauthenticated requests. Local SQL and CRUD functionality remain accessible.

If a credential has ever been committed, rotate/revoke it at the provider immediately. Removing it from current files does not remove it from Git history.

## 🧪 Tests

Run the offline configuration and missing-key tests:

```bash
python -m unittest discover -s tests -v
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Built with ❤️ for cricket analytics enthusiasts and data science learners.

---
**🏏 Cricbuzz LiveStats** - Where Cricket Meets Data Science!
