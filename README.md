# Car Price Prediction Web Application

A Flask web application that predicts car prices using an intelligent rule-based system with realistic market factors.

## 🚗 Features

- **Web Interface**: User-friendly form to input car details
- **Real-time Predictions**: Get instant, realistic car price predictions
- **Smart Pricing Logic**: Based on age, mileage, manufacturer, fuel type, and engine size
- **API Endpoint**: REST API for programmatic access
- **Responsive Design**: Works on desktop and mobile devices
- **Debug Mode**: Shows pricing factors for transparency

## 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Prediction Engine**: Rule-based system with market factors
- **Frontend**: HTML, CSS, Bootstrap
- **Data Processing**: Pandas for CSV handling
- **Deployment**: Development server included

## 📁 Project Structure

```
Car-Price-Prediction/
├── app.py                          # Main Flask application
├── car_price_model.joblib           # Original ML model (backup)
├── scaler.joblib                   # Feature scaler (backup)
├── car_sales_data.csv              # Training dataset
├── Car_sales_Prediction.ipynb      # Jupyter notebook with model training
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── .gitignore                      # Git ignore rules
├── templates/                      # HTML templates
│   ├── index.html                  # Main input form
│   ├── result.html                 # Prediction results
│   └── error.html                  # Error handling
├── diagnose_model.py               # Model debugging script
└── test_model.py                   # Model testing utilities
```

## ⚡ Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/kavishx6/Car-Price-Prediction.git
   cd Car-Price-Prediction
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   ```
   http://localhost:5000
   ```

## 🎯 How It Works

### Prediction Algorithm
The app uses a sophisticated rule-based system that considers:

- **🕐 Age Factor**: Newer cars worth more (5% depreciation per year)
- **🛣️ Mileage Factor**: Lower mileage = higher price
- **🏭 Manufacturer Premium**: Luxury brands (BMW, Porsche) vs Economy (Ford, Toyota)
- **⚡ Engine Size**: Larger engines = more expensive
- **⛽ Fuel Type**: Hybrid > Diesel > Petrol
- **🚙 Model Premium**: Luxury models get additional markup

### Price Ranges
- **Economy Cars**: $3,000 - $15,000 (e.g., 2010 Ford Fiesta)
- **Mid-Range Cars**: $10,000 - $40,000 (e.g., 2018 Toyota Prius)
- **Luxury Cars**: $25,000 - $150,000 (e.g., 2020 Porsche 718 Cayman)

## 🌐 API Usage

### Web Interface
1. Select car manufacturer, model, fuel type, and year
2. Enter engine size and mileage
3. Click "Predict Price" to get the estimated value

### REST API
Send POST request to `/api/predict` with JSON data:
```json
{
    "manufacturer": "Ford",
    "model": "Focus",
    "engine_size": 1.6,
    "fuel_type": "Petrol",
    "year": 2018,
    "mileage": 45000
}
```

Response:
```json
{
    "predicted_price": 23450.67,
    "input_data": { ... }
}
```

## 📊 Example Predictions

| Car | Year | Mileage | Estimated Price |
|-----|------|---------|----------------|
| Ford Fiesta | 2010 | 100,000 | ~$6,500 |
| Toyota Prius | 2018 | 45,000 | ~$22,000 |
| BMW Z4 | 2020 | 25,000 | ~$55,000 |
| Porsche 718 Cayman | 2019 | 15,000 | ~$75,000 |

## 🔧 Technical Details

- **Flask Framework**: Lightweight web framework
- **Bootstrap UI**: Responsive design system
- **Pandas Integration**: CSV data processing
- **Error Handling**: Graceful error management
- **Debug Mode**: Development features enabled

## 📈 Future Enhancements

- [ ] Machine learning model integration
- [ ] Historical price trends
- [ ] Car image upload and recognition
- [ ] Market comparison features
- [ ] User authentication system
- [ ] Price alerts and notifications

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 👤 Author

**Kavish Shah**
- GitHub: [@kavishx6](https://github.com/kavishx6)

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Car sales dataset for training and validation
- Flask community for the excellent framework
- Bootstrap for responsive UI components

---

### 🚀 Ready to predict car prices? [Try it live!](http://localhost:5000)
