"""
Simple AI Door Lock Agent - Face Detection Simulation
A simplified version using only OpenCV (no face_recognition dependency)
"""

import cv2
import numpy as np
import os
import time
import json
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, filedialog

class SimpleDoorLockAgent:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.video_capture = None
        self.is_running = False
        self.access_log = []
        self.known_faces_dir = "known_faces"
        self.log_file = "access_log.json"
        self.known_face_templates = []  # Store face templates
        self.known_face_names = []
        
        # Create directories if they don't exist
        os.makedirs(self.known_faces_dir, exist_ok=True)
        
        # Load existing known faces
        self.load_known_faces()
        
    def load_known_faces(self):
        """Load known faces from the known_faces directory"""
        print("Loading known faces...")
        
        if not os.path.exists(self.known_faces_dir):
            print(f"Directory {self.known_faces_dir} not found. Creating it...")
            os.makedirs(self.known_faces_dir, exist_ok=True)
            return
            
        face_files = [f for f in os.listdir(self.known_faces_dir) 
                     if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        
        if not face_files:
            print(f"No face images found in {self.known_faces_dir}")
            print("Please add face images to the 'known_faces' directory")
            return
            
        for face_file in face_files:
            image_path = os.path.join(self.known_faces_dir, face_file)
            try:
                # Load the image
                face_image = cv2.imread(image_path)
                if face_image is not None:
                    # Convert to grayscale
                    gray_face = cv2.cvtColor(face_image, cv2.COLOR_BGR2GRAY)
                    
                    # Detect faces in the image
                    faces = self.face_cascade.detectMultiScale(gray_face, 1.1, 4)
                    
                    if len(faces) > 0:
                        # Use the first face found
                        (x, y, w, h) = faces[0]
                        face_roi = gray_face[y:y+h, x:x+w]
                        
                        # Resize to standard size for comparison
                        face_roi = cv2.resize(face_roi, (100, 100))
                        
                        self.known_face_templates.append(face_roi)
                        # Extract name from filename (remove extension)
                        name = os.path.splitext(face_file)[0]
                        self.known_face_names.append(name)
                        print(f"Loaded face: {name}")
                    else:
                        print(f"No face found in {face_file}")
                        
            except Exception as e:
                print(f"Error loading {face_file}: {str(e)}")
                
        print(f"Loaded {len(self.known_face_names)} known faces")
        
    def initialize_webcam(self):
        """Initialize webcam for video capture"""
        try:
            self.video_capture = cv2.VideoCapture(0)
            if not self.video_capture.isOpened():
                raise Exception("Could not open webcam")
            print("Webcam initialized successfully")
            return True
        except Exception as e:
            print(f"Error initializing webcam: {str(e)}")
            return False
            
    def compare_faces(self, face1, face2):
        """Compare two face images using template matching"""
        try:
            # Resize both faces to same size
            face1 = cv2.resize(face1, (100, 100))
            face2 = cv2.resize(face2, (100, 100))
            
            # Calculate correlation coefficient
            result = cv2.matchTemplate(face1, face2, cv2.TM_CCOEFF_NORMED)
            similarity = np.max(result)
            
            return similarity
        except Exception as e:
            print(f"Error comparing faces: {str(e)}")
            return 0.0
            
    def detect_and_recognize_faces(self, frame):
        """Detect faces in frame and compare with known faces"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
        
        face_info = []
        access_granted = False
        recognized_name = "Unknown"
        
        for (x, y, w, h) in faces:
            # Extract face region
            face_roi = gray[y:y+h, x:x+w]
            face_roi = cv2.resize(face_roi, (100, 100))
            
            # Compare with known faces
            best_match = 0.0
            best_name = "Unknown"
            
            for i, template in enumerate(self.known_face_templates):
                similarity = self.compare_faces(face_roi, template)
                if similarity > best_match:
                    best_match = similarity
                    best_name = self.known_face_names[i]
            
            # Threshold for recognition (adjust as needed)
            if best_match > 0.6:  # 60% similarity threshold
                access_granted = True
                recognized_name = best_name
                color = (0, 255, 0)  # Green for recognized
            else:
                color = (0, 0, 255)  # Red for unknown
            
            face_info.append({
                'rect': (x, y, w, h),
                'name': best_name,
                'similarity': best_match,
                'color': color
            })
            
        return face_info, access_granted, recognized_name
        
    def log_access_attempt(self, name, granted, timestamp=None):
        """Log access attempts to file"""
        if timestamp is None:
            timestamp = datetime.now().isoformat()
            
        log_entry = {
            "timestamp": timestamp,
            "name": name,
            "access_granted": granted
        }
        
        self.access_log.append(log_entry)
        
        # Save to file
        try:
            with open(self.log_file, 'w') as f:
                json.dump(self.access_log, f, indent=2)
        except Exception as e:
            print(f"Error saving log: {str(e)}")
            
    def run_face_detection(self):
        """Main face detection loop"""
        if not self.initialize_webcam():
            return
            
        self.is_running = True
        print("Starting face detection...")
        print("Press 'q' to quit, 'a' to add new face")
        
        last_access_time = 0
        access_cooldown = 3  # seconds between access attempts
        
        while self.is_running:
            ret, frame = self.video_capture.read()
            if not ret:
                print("Failed to read frame from webcam")
                break
                
            # Detect and recognize faces
            face_info, access_granted, recognized_name = self.detect_and_recognize_faces(frame)
            
            # Draw rectangles around faces and labels
            for info in face_info:
                (x, y, w, h) = info['rect']
                name = info['name']
                color = info['color']
                similarity = info['similarity']
                
                # Draw rectangle around face
                cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
                
                # Draw label with similarity score
                label = f"{name} ({similarity:.2f})"
                cv2.rectangle(frame, (x, y-35), (x+w, y), color, cv2.FILLED)
                font = cv2.FONT_HERSHEY_DUPLEX
                cv2.putText(frame, label, (x + 6, y - 6), font, 0.6, (255, 255, 255), 1)
                
            # Display access status
            current_time = time.time()
            if access_granted and (current_time - last_access_time) > access_cooldown:
                cv2.putText(frame, "ACCESS GRANTED", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                self.log_access_attempt(recognized_name, True)
                last_access_time = current_time
                print(f"Access granted for: {recognized_name}")
            elif len(face_info) > 0 and not access_granted and (current_time - last_access_time) > access_cooldown:
                cv2.putText(frame, "ACCESS DENIED", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                self.log_access_attempt("Unknown", False)
                last_access_time = current_time
                print("Access denied for unknown person")
            else:
                cv2.putText(frame, "Scanning...", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
                
            # Display frame
            cv2.imshow('Simple Door Lock Agent - Face Detection', frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('a'):
                self.add_new_face_gui()
                
        self.cleanup()
        
    def add_new_face_gui(self):
        """Open GUI to add new authorized faces"""
        root = tk.Tk()
        root.title("Add New Authorized Face")
        root.geometry("400x300")
        
        def capture_face():
            name = name_entry.get().strip()
            if not name:
                messagebox.showerror("Error", "Please enter a name")
                return
                
            # Capture current frame
            ret, frame = self.video_capture.read()
            if ret:
                # Save the frame
                filename = f"{name}.jpg"
                filepath = os.path.join(self.known_faces_dir, filename)
                cv2.imwrite(filepath, frame)
                
                # Reload known faces
                self.load_known_faces()
                messagebox.showinfo("Success", f"Face added for {name}")
                root.destroy()
            else:
                messagebox.showerror("Error", "Failed to capture frame")
                
        # GUI elements
        tk.Label(root, text="Enter name for the new face:", font=("Arial", 12)).pack(pady=20)
        name_entry = tk.Entry(root, font=("Arial", 12), width=30)
        name_entry.pack(pady=10)
        
        tk.Button(root, text="Capture & Add Face", command=capture_face, 
                 font=("Arial", 12), bg="green", fg="white").pack(pady=20)
        
        tk.Label(root, text="Position the person in front of the camera\nand click 'Capture & Add Face'", 
                font=("Arial", 10), fg="gray").pack(pady=10)
        
        root.mainloop()
        
    def cleanup(self):
        """Clean up resources"""
        self.is_running = False
        if self.video_capture:
            self.video_capture.release()
        cv2.destroyAllWindows()
        print("Cleanup completed")
        
    def view_access_log(self):
        """Display access log in a GUI"""
        root = tk.Tk()
        root.title("Access Log")
        root.geometry("600x400")
        
        # Load log data
        try:
            with open(self.log_file, 'r') as f:
                log_data = json.load(f)
        except:
            log_data = []
            
        # Create text widget with scrollbar
        text_frame = tk.Frame(root)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        text_widget = tk.Text(text_frame, font=("Courier", 10))
        scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)
        
        # Display log entries
        for entry in reversed(log_data[-50:]):  # Show last 50 entries
            status = "GRANTED" if entry['access_granted'] else "DENIED"
            timestamp = entry['timestamp']
            name = entry['name']
            text_widget.insert(tk.END, f"{timestamp} | {name} | {status}\n")
            
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        root.mainloop()

def main():
    """Main function to run the Simple Door Lock Agent"""
    print("Simple AI Door Lock Agent - Face Detection Simulation")
    print("=" * 60)
    
    agent = SimpleDoorLockAgent()
    
    try:
        print("\nStarting the face detection system...")
        print("Instructions:")
        print("- Press 'q' to quit")
        print("- Press 'a' to add new authorized face")
        print("- Press 'l' to view access log")
        print("\nMake sure you have added some face images to the 'known_faces' directory!")
        
        # Start face detection
        agent.run_face_detection()
                
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        agent.cleanup()

if __name__ == "__main__":
    main()
