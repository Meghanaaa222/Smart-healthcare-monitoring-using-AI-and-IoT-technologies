# AIS Ambulance - Intelligent Emergency Medical System

## Overview
The AIS (Artificial Intelligence System) Ambulance is an innovative final year engineering project that combines real-time health monitoring with AI-powered cardiovascular risk assessment. This system integrates hardware sensors, machine learning algorithms, and user-friendly interfaces to provide intelligent emergency medical services.

## Features

### 🏥 Real-Time Health Monitoring
- **Pulse Oximetry**: Heart rate and SpO2 (blood oxygen saturation) measurement
- **Temperature Monitoring**: Body temperature tracking
- **Multi-sensor Integration**: MAX30102 sensor with Arduino-based data collection
- **Serial Communication**: Real-time data transmission between hardware and software

### 🤖 AI-Powered Risk Assessment
- **Cardiovascular Risk Prediction**: Binary classification (Low/High risk)
- **CatBoost Machine Learning Model**: Advanced gradient boosting algorithm
- **47+ Medical Features**: Comprehensive health parameter analysis
- **Demographic-Aware Predictions**: Age and gender-specific risk assessment

### 🎯 Dual-Purpose System
1. **Health Monitoring Interface**: Patient data collection and risk assessment
2. **Activity Detection System**: CNN-LSTM model for suspicious activity detection

## System Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Hardware      │    │   Data Processing│    │   AI Models     │
│                 │    │                  │    │                 │
│ MAX30102 Sensor │───▶│ Serial Reader    │───▶│ CatBoost        │
│ Arduino Board   │    │ Data Fusion      │    │ CNN-LSTM        │
│ Temperature     │    │ Preprocessing    │    │ Risk Predictor  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │   GUI Interface │
                       │                 │
                       │ Patient Input   │
                       │ Real-time Data  │
                       │ Risk Assessment │
                       └─────────────────┘
```

## Hardware Requirements

### Components
- **Arduino Board** (Uno/Nano compatible)
- **MAX30102 Pulse Oximeter Sensor**
- **Connecting Wires**
- **Breadboard** (optional)
- **USB Cable** for Arduino connection

### Connections
```
MAX30102    Arduino
VIN    ──── 3.3V
GND    ──── GND
SDA    ──── A4 (SDA)
SCL    ──── A5 (SCL)
```

## Software Requirements

### Dependencies
```bash
pip install pandas numpy scikit-learn
pip install catboost joblib
pip install tkinter pillow
pip install opencv-python keras tensorflow
pip install pyserial
pip install matplotlib seaborn
pip install imbalanced-learn
```

### Python Version
- Python 3.7 or higher recommended

## Installation & Setup

### 1. Hardware Setup
1. Connect MAX30102 sensor to Arduino as per connection diagram
2. Upload `pulse/pulse.ino` to Arduino board
3. Connect Arduino to computer via USB
4. Note the COM port (e.g., COM3 on Windows)

### 2. Software Setup
1. Clone or download the project files
2. Install required Python packages
3. Update COM port in `final_predict.py` (line 29)
4. Ensure all CSV data files are in the project directory

### 3. Model Training (Optional)
```bash
python train.py
```
This will train the CatBoost model and save it as `catboost_model.pkl`

## Usage

### Health Monitoring Interface
```bash
python ambulancegui.py
```

**Features:**
- Dataset upload and model creation
- Patient information input (age, gender)
- Real-time sensor data collection
- Cardiovascular risk prediction
- Results display and logging

### Activity Detection Interface
```bash
python maingui.py
```

**Features:**
- Model training visualization
- Evaluation metrics display
- Video-based activity detection
- Suspicious behavior classification

## File Structure

```
AIS_Ambulance/
├── ambulancegui.py          # Main health monitoring GUI
├── maingui.py              # Activity detection GUI
├── final_predict.py        # Prediction engine
├── train.py               # Model training script
├── sensor.py              # Sensor data reader
├── precise.py             # Patient data generator
├── catboost_model.pkl     # Trained ML model
├── data01.csv             # Training dataset
├── patient_data.csv       # Patient records
├── pulse/
│   ├── pulse.ino          # Arduino sensor code
│   └── serial_pulse*.ino  # Alternative sensor implementations
└── README.md              # This file
```

## Dataset Information

The system uses a comprehensive medical dataset with 47+ features including:

### Vital Signs
- Heart Rate, Blood Pressure (Systolic/Diastolic)
- Respiratory Rate, Temperature, SpO2
- Urine Output

### Blood Parameters
- Hematocrit, RBC, MCH, MCHC, MCV, RDW
- Leucocyte, Platelets, Neutrophils, Basophils, Lymphocyte
- Creatinine, Urea Nitrogen, Glucose
- Blood Potassium, Sodium, Calcium, Chloride
- pH, Bicarbonate, Lactic Acid, PCO2

### Medical History
- Age, Gender, BMI
- Hypertension, Atrial Fibrillation, CHD
- Diabetes, Anemia, Depression
- Hyperlipemia, Renal Failure, COPD

## Machine Learning Pipeline

### 1. Data Preprocessing
- Missing value imputation using mean strategy
- SMOTE for handling class imbalance
- Feature scaling and normalization

### 2. Model Training
- **Algorithm**: CatBoost Classifier
- **Features**: 47 medical parameters
- **Target**: Binary classification (0: Low risk, 1: High risk)
- **Validation**: Train-test split (70-30)

### 3. Prediction Process
1. Collect real-time sensor data
2. Generate demographic-specific baselines
3. Combine sensor readings with patient info
4. Apply trained model for risk assessment
5. Display results with confidence scores

## Technical Specifications

### Communication Protocol
- **Serial Port**: COM3 (configurable)
- **Baud Rate**: 115200
- **Data Format**: CSV-like string transmission
- **Timeout**: 1 second

### Sensor Specifications
- **Heart Rate Range**: 30-220 BPM
- **SpO2 Range**: 70-100%
- **Temperature Range**: 25-45°C
- **Sampling Rate**: 25 samples/second
- **Resolution**: 16-bit ADC

## Troubleshooting

### Common Issues

**Serial Port Connection Failed**
```python
# Update COM port in final_predict.py
ser = serial.Serial('COM3', 115200, timeout=1)  # Change COM3 to your port
```

**Model File Not Found**
```bash
# Retrain the model
python train.py
```

**Sensor Not Detected**
- Check Arduino connections
- Verify MAX30102 wiring
- Ensure proper power supply (3.3V)

**Invalid Sensor Readings**
- Clean sensor surface
- Ensure proper finger placement
- Wait for sensor stabilization (10-15 seconds)

## Future Enhancements

### Planned Features
- **Cloud Integration**: Real-time data upload to hospital systems
- **Mobile App**: Companion mobile application
- **Additional Sensors**: ECG, blood pressure cuff integration
- **Advanced Analytics**: Trend analysis and predictive modeling
- **Telemedicine**: Video consultation capabilities

### Technical Improvements
- **Model Optimization**: Hyperparameter tuning and ensemble methods
- **Real-time Processing**: Streaming data analysis
- **Edge Computing**: On-device inference capabilities
- **Security**: Data encryption and secure transmission

## Contributing

This project was developed as a final year engineering project. For academic or research purposes:

1. Fork the repository
2. Create feature branches
3. Follow coding standards
4. Add comprehensive documentation
5. Submit pull requests with detailed descriptions

## License

This project is developed for educational and research purposes. Please ensure proper attribution when using or modifying the code.

## Acknowledgments

- **Hardware**: MAX30102 sensor library and Arduino community
- **Machine Learning**: CatBoost developers and scikit-learn contributors
- **Dataset**: Medical research community for cardiovascular risk factors
- **GUI Framework**: Tkinter and PIL/Pillow developers

## Contact

For questions, suggestions, or collaboration opportunities related to this project, please reach out through appropriate academic channels.

---

**Note**: This system is designed for educational and research purposes. It should not be used as a substitute for professional medical diagnosis or treatment. Always consult qualified healthcare professionals for medical decisions.