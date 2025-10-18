# 🚪 AI Door Lock Agent - Face Detection Simulation

A comprehensive facial recognition system for access control using OpenCV and face_recognition libraries. This system can detect faces in real-time, compare them with a database of known faces, and grant or deny access accordingly.

## ✨ Features

- **Real-time Face Detection**: Uses webcam to capture and process video frames
- **Face Recognition**: Compares detected faces with known authorized faces
- **Access Control**: Grants or denies access based on face recognition results
- **Visual Feedback**: Clear on-screen messages for access granted/denied
- **Sound Notifications**: Audio feedback for access attempts (configurable)
- **Access Logging**: Logs all access attempts with timestamps
- **GUI Interface**: Easy-to-use interface for adding new authorized faces
- **Access Log Viewer**: View and analyze access history

## 🛠️ Installation

### Prerequisites

- Python 3.7 or higher
- Webcam/camera
- Windows, macOS, or Linux

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: The `face_recognition` library requires `dlib`, which may need additional setup:

#### For Windows:
```bash
pip install cmake
pip install dlib
pip install face_recognition
```

#### For macOS:
```bash
brew install cmake
pip install dlib
pip install face_recognition
```

#### For Linux (Ubuntu/Debian):
```bash
sudo apt-get install cmake
sudo apt-get install libopenblas-dev liblapack-dev
pip install dlib
pip install face_recognition
```

### Step 2: Prepare Known Faces

1. Create a `known_faces` directory in your project folder
2. Add face images (JPG, PNG) of authorized persons
3. Name the files with the person's name (e.g., `john.jpg`, `jane.png`)

**Important**: Each image should contain only one clear face for best results.

## 🚀 Usage

### Basic Usage

```bash
python door_lock_agent.py
```

### Controls

- **'q'**: Quit the application
- **'a'**: Add new authorized face (opens GUI)
- **'l'**: View access log

### Adding New Faces

1. Run the application
2. Press 'a' to open the face addition interface
3. Enter the person's name
4. Position the person in front of the camera
5. Click "Capture & Add Face"

## 📁 Project Structure

```
Face Recognition AI/
├── door_lock_agent.py      # Main application
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── known_faces/           # Directory for authorized face images
│   ├── john.jpg
│   ├── jane.png
│   └── ...
├── access_log.json        # Access attempt logs (auto-generated)
└── known_faces/           # Directory for face images
```

## 🔧 Configuration

### Face Recognition Settings

You can modify these parameters in the code:

- **Face Distance Threshold**: Currently set to 0.6 (lower = more strict)
- **Access Cooldown**: 3 seconds between access attempts
- **Frame Processing**: 0.25x scale for faster processing

### Sound Notifications

To enable sound notifications:

1. Add sound files (`access_granted.wav`, `access_denied.wav`) to the project directory
2. Uncomment the sound playing lines in the code

## 📊 Access Logging

The system automatically logs all access attempts to `access_log.json`:

```json
[
  {
    "timestamp": "2024-01-15T10:30:45.123456",
    "name": "John",
    "access_granted": true
  },
  {
    "timestamp": "2024-01-15T10:31:12.654321",
    "name": "Unknown",
    "access_granted": false
  }
]
```

## 🎯 How It Works

1. **Load Known Faces**: System loads and encodes all face images from the `known_faces` directory
2. **Initialize Webcam**: Opens the default camera for video capture
3. **Real-time Processing**: 
   - Captures video frames
   - Detects faces in each frame
   - Encodes detected faces
   - Compares with known face encodings
4. **Access Decision**: 
   - If match found: Grant access
   - If no match: Deny access
5. **Feedback**: Display result and log the attempt

## 🔒 Security Considerations

- This is a **simulation** for educational purposes
- For real security applications, consider additional factors:
  - Multi-factor authentication
  - Anti-spoofing measures
  - Secure storage of face encodings
  - Network security if using remote cameras

## 🐛 Troubleshooting

### Common Issues

1. **"No face images found"**
   - Add face images to the `known_faces` directory
   - Ensure images are in JPG, PNG, or JPEG format

2. **"Could not open webcam"**
   - Check if webcam is connected and not used by another application
   - Try changing the camera index (0, 1, 2, etc.)

3. **Poor recognition accuracy**
   - Use clear, well-lit face images
   - Ensure faces are looking directly at the camera
   - Avoid blurry or low-resolution images

4. **Installation issues with face_recognition**
   - Follow the platform-specific installation instructions above
   - Consider using a virtual environment

### Performance Tips

- Ensure good lighting for better face detection
- Position faces directly in front of the camera
- Use high-quality face images for the database
- Close other applications using the camera

## 📈 Advanced Features

### Custom Sound Notifications

Add your own sound files and uncomment the sound playing code:

```python
# In the play_access_sound method
if granted:
    playsound.playsound("your_success_sound.wav")
else:
    playsound.playsound("your_denied_sound.wav")
```

### Relay Control (Hardware Integration)

For actual door control, you can add relay control:

```python
import RPi.GPIO as GPIO  # For Raspberry Pi

def control_door_relay(granted):
    if granted:
        GPIO.output(RELAY_PIN, GPIO.HIGH)  # Open door
        time.sleep(2)  # Keep door open for 2 seconds
        GPIO.output(RELAY_PIN, GPIO.LOW)   # Close door
```

## 🤝 Contributing

Feel free to contribute improvements:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter issues:

1. Check the troubleshooting section above
2. Ensure all dependencies are properly installed
3. Verify your webcam is working with other applications
4. Check the console output for error messages

---

**Happy Coding! 🎉**

*This AI Door Lock Agent demonstrates the power of computer vision and machine learning in access control systems.*
