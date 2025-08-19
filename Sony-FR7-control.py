import tkinter as tk
from tkinter import ttk, messagebox
import socket
import struct
import threading
import time

class SonyFR7Controller:
    def __init__(self, root):
        self.root = root
        self.root.title("Sony FR7 PTZ Camera Controller")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Camera connection settings
        self.camera_ip = tk.StringVar(value="192.168.1.100")
        self.camera_port = 52381
        self.socket = None
        self.sequence_number = 0
        
        # Movement settings
        self.pan_speed = tk.IntVar(value=8)
        self.tilt_speed = tk.IntVar(value=8)
        self.rotation_mode = tk.BooleanVar(value=False)  # False = Normal, True = 90° Rotated
        
        # Create GUI
        self.create_widgets()
        
    def create_widgets(self):
        # Connection Frame
        conn_frame = ttk.LabelFrame(self.root, text="Camera Connection", padding="10")
        conn_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(conn_frame, text="Camera IP:").grid(row=0, column=0, sticky="w")
        ip_entry = ttk.Entry(conn_frame, textvariable=self.camera_ip, width=15)
        ip_entry.grid(row=0, column=1, padx=5)
        
        self.connect_btn = ttk.Button(conn_frame, text="Connect", command=self.connect_camera)
        self.connect_btn.grid(row=0, column=2, padx=5)
        
        self.status_label = ttk.Label(conn_frame, text="Disconnected", foreground="red")
        self.status_label.grid(row=0, column=3, padx=10)
        
        # Orientation Frame
        orient_frame = ttk.LabelFrame(self.root, text="Camera Orientation", padding="10")
        orient_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Radiobutton(orient_frame, text="Normal (Horizontal)", variable=self.rotation_mode, 
                       value=False).pack(anchor="w")
        ttk.Radiobutton(orient_frame, text="Rotated 90° (Vertical)", variable=self.rotation_mode, 
                       value=True).pack(anchor="w")
        
        # Speed Control Frame
        speed_frame = ttk.LabelFrame(self.root, text="Movement Speed", padding="10")
        speed_frame.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(speed_frame, text="Pan Speed:").grid(row=0, column=0, sticky="w")
        pan_scale = ttk.Scale(speed_frame, from_=1, to=24, orient="horizontal", 
                             variable=self.pan_speed, length=150)
        pan_scale.grid(row=0, column=1, padx=5)
        ttk.Label(speed_frame, textvariable=self.pan_speed, width=3).grid(row=0, column=2)
        
        ttk.Label(speed_frame, text="Tilt Speed:").grid(row=1, column=0, sticky="w")
        tilt_scale = ttk.Scale(speed_frame, from_=1, to=24, orient="horizontal", 
                              variable=self.tilt_speed, length=150)
        tilt_scale.grid(row=1, column=1, padx=5)
        ttk.Label(speed_frame, textvariable=self.tilt_speed, width=3).grid(row=1, column=2)
        
        # Control Panel Frame
        control_frame = ttk.LabelFrame(self.root, text="Pan/Tilt Control", padding="20")
        control_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Create directional buttons in a cross pattern
        self.create_control_buttons(control_frame)
        
        # Preset and Home buttons
        preset_frame = ttk.Frame(control_frame)
        preset_frame.pack(pady=20)
        
        ttk.Button(preset_frame, text="Home Position", 
                  command=self.home_camera).pack(side="left", padx=5)
        ttk.Button(preset_frame, text="Stop Movement", 
                  command=self.stop_movement).pack(side="left", padx=5)
        
    def create_control_buttons(self, parent):
        # Create a grid for directional controls
        btn_frame = ttk.Frame(parent)
        btn_frame.pack()
        
        # Button style
        btn_width = 8
        btn_height = 2
        
        # Up button
        self.up_btn = tk.Button(btn_frame, text="↑\nUP", width=btn_width, height=btn_height,
                               font=("Arial", 10, "bold"))
        self.up_btn.grid(row=0, column=1, padx=2, pady=2)
        self.up_btn.bind("<Button-1>", lambda e: self.start_movement("up"))
        self.up_btn.bind("<ButtonRelease-1>", lambda e: self.stop_movement())
        
        # Left and Right buttons
        self.left_btn = tk.Button(btn_frame, text="←\nLEFT", width=btn_width, height=btn_height,
                                 font=("Arial", 10, "bold"))
        self.left_btn.grid(row=1, column=0, padx=2, pady=2)
        self.left_btn.bind("<Button-1>", lambda e: self.start_movement("left"))
        self.left_btn.bind("<ButtonRelease-1>", lambda e: self.stop_movement())
        
        self.right_btn = tk.Button(btn_frame, text="→\nRIGHT", width=btn_width, height=btn_height,
                                  font=("Arial", 10, "bold"))
        self.right_btn.grid(row=1, column=2, padx=2, pady=2)
        self.right_btn.bind("<Button-1>", lambda e: self.start_movement("right"))
        self.right_btn.bind("<ButtonRelease-1>", lambda e: self.stop_movement())
        
        # Down button
        self.down_btn = tk.Button(btn_frame, text="↓\nDOWN", width=btn_width, height=btn_height,
                                 font=("Arial", 10, "bold"))
        self.down_btn.grid(row=2, column=1, padx=2, pady=2)
        self.down_btn.bind("<Button-1>", lambda e: self.start_movement("down"))
        self.down_btn.bind("<ButtonRelease-1>", lambda e: self.stop_movement())
        
        # Diagonal buttons
        self.up_left_btn = tk.Button(btn_frame, text="↖", width=4, height=1)
        self.up_left_btn.grid(row=0, column=0, padx=2, pady=2)
        self.up_left_btn.bind("<Button-1>", lambda e: self.start_movement("up_left"))
        self.up_left_btn.bind("<ButtonRelease-1>", lambda e: self.stop_movement())
        
        self.up_right_btn = tk.Button(btn_frame, text="↗", width=4, height=1)
        self.up_right_btn.grid(row=0, column=2, padx=2, pady=2)
        self.up_right_btn.bind("<Button-1>", lambda e: self.start_movement("up_right"))
        self.up_right_btn.bind("<ButtonRelease-1>", lambda e: self.stop_movement())
        
        self.down_left_btn = tk.Button(btn_frame, text="↙", width=4, height=1)
        self.down_left_btn.grid(row=2, column=0, padx=2, pady=2)
        self.down_left_btn.bind("<Button-1>", lambda e: self.start_movement("down_left"))
        self.down_left_btn.bind("<ButtonRelease-1>", lambda e: self.stop_movement())
        
        self.down_right_btn = tk.Button(btn_frame, text="↘", width=4, height=1)
        self.down_right_btn.grid(row=2, column=2, padx=2, pady=2)
        self.down_right_btn.bind("<Button-1>", lambda e: self.start_movement("down_right"))
        self.down_right_btn.bind("<ButtonRelease-1>", lambda e: self.stop_movement())
        
        # Stop button in center
        self.stop_btn = tk.Button(btn_frame, text="STOP", width=btn_width, height=btn_height,
                                 bg="red", fg="white", font=("Arial", 10, "bold"))
        self.stop_btn.grid(row=1, column=1, padx=2, pady=2)
        self.stop_btn.bind("<Button-1>", lambda e: self.stop_movement())
        
    def connect_camera(self):
        try:
            if self.socket:
                self.socket.close()
                
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            self.socket.settimeout(5.0)
            
            # Test connection with a simple inquiry
            test_command = self.create_visca_packet([0x81, 0x09, 0x04, 0x00, 0xFF])  # Power inquiry
            self.socket.sendto(test_command, (self.camera_ip.get(), self.camera_port))
            
            # Try to receive response
            response, addr = self.socket.recvfrom(1024)
            
            self.status_label.config(text="Connected", foreground="green")
            self.connect_btn.config(text="Disconnect")
            messagebox.showinfo("Success", f"Connected to camera at {self.camera_ip.get()}")
            
        except Exception as e:
            self.status_label.config(text="Connection Failed", foreground="red")
            messagebox.showerror("Connection Error", f"Failed to connect: {str(e)}")
            if self.socket:
                self.socket.close()
                self.socket = None
    
    def create_visca_packet(self, visca_command):
        """Create a VISCA over IP packet"""
        payload_type = [0x01, 0x00]  # VISCA command
        payload_length = [0x00, len(visca_command)]
        sequence_num = struct.pack(">I", self.sequence_number)
        self.sequence_number += 1
        
        header = payload_type + payload_length + list(sequence_num)
        packet = bytes(header + visca_command)
        return packet
    
    def send_command(self, visca_command):
        """Send VISCA command to camera"""
        if not self.socket:
            messagebox.showwarning("Warning", "Camera not connected")
            return False
            
        try:
            packet = self.create_visca_packet(visca_command)
            self.socket.sendto(packet, (self.camera_ip.get(), self.camera_port))
            return True
        except Exception as e:
            messagebox.showerror("Command Error", f"Failed to send command: {str(e)}")
            return False
    
    def get_movement_command(self, direction):
        """Get the appropriate VISCA command based on direction and rotation mode"""
        pan_speed = self.pan_speed.get()
        tilt_speed = self.tilt_speed.get()
        
        # Base command structure: 0x81, 0x01, 0x06, 0x01, pan_speed, tilt_speed, pan_dir, tilt_dir, 0xFF
        base_cmd = [0x81, 0x01, 0x06, 0x01, pan_speed, tilt_speed]
        
        # Normal movement mappings
        normal_movements = {
            "up": [0x03, 0x01],        # Pan stop, Tilt up
            "down": [0x03, 0x02],      # Pan stop, Tilt down  
            "left": [0x01, 0x03],      # Pan left, Tilt stop
            "right": [0x02, 0x03],     # Pan right, Tilt stop
            "up_left": [0x01, 0x01],   # Pan left, Tilt up
            "up_right": [0x02, 0x01],  # Pan right, Tilt up
            "down_left": [0x01, 0x02], # Pan left, Tilt down
            "down_right": [0x02, 0x02] # Pan right, Tilt down
        }
        
        # Rotated movement mappings (90° clockwise rotation)
        rotated_movements = {
            "up": [0x02, 0x03],        # Pan right (was tilt up)
            "down": [0x01, 0x03],      # Pan left (was tilt down)
            "left": [0x03, 0x01],      # Tilt up (was pan left)
            "right": [0x03, 0x02],     # Tilt down (was pan right)
            "up_left": [0x02, 0x01],   # Pan right, Tilt up
            "up_right": [0x02, 0x02],  # Pan right, Tilt down
            "down_left": [0x01, 0x01], # Pan left, Tilt up
            "down_right": [0x01, 0x02] # Pan left, Tilt down
        }
        
        movements = rotated_movements if self.rotation_mode.get() else normal_movements
        
        if direction in movements:
            return base_cmd + movements[direction] + [0xFF]
        return None
    
    def start_movement(self, direction):
        """Start camera movement in specified direction"""
        command = self.get_movement_command(direction)
        if command:
            self.send_command(command)
    
    def stop_movement(self):
        """Stop camera movement"""
        pan_speed = self.pan_speed.get()
        tilt_speed = self.tilt_speed.get()
        stop_cmd = [0x81, 0x01, 0x06, 0x01, pan_speed, tilt_speed, 0x03, 0x03, 0xFF]
        self.send_command(stop_cmd)
    
    def home_camera(self):
        """Move camera to home position"""
        home_cmd = [0x81, 0x01, 0x06, 0x04, 0xFF]
        self.send_command(home_cmd)
        messagebox.showinfo("Info", "Camera moving to home position...")

def main():
    root = tk.Tk()
    app = SonyFR7Controller(root)
    
    # Add keyboard bindings
    def on_key_press(event):
        key_mappings = {
            'w': 'up', 'W': 'up',
            's': 'down', 'S': 'down', 
            'a': 'left', 'A': 'left',
            'd': 'right', 'D': 'right',
            'q': 'up_left', 'Q': 'up_left',
            'e': 'up_right', 'E': 'up_right',
            'z': 'down_left', 'Z': 'down_left',
            'c': 'down_right', 'C': 'down_right'
        }
        
        if event.char in key_mappings:
            app.start_movement(key_mappings[event.char])
    
    def on_key_release(event):
        if event.char.lower() in 'wasdqezc':
            app.stop_movement()
    
    root.bind('<KeyPress>', on_key_press)
    root.bind('<KeyRelease>', on_key_release)
    root.focus_set()
    
    # Instructions
    instructions = """
Keyboard Controls:
W/A/S/D - Up/Left/Down/Right
Q/E/Z/C - Diagonal movements
Any key release - Stop movement

Click and hold buttons for continuous movement.
Select rotation mode if camera is mounted sideways.
"""
    
    info_frame = ttk.LabelFrame(root, text="Instructions", padding="10")
    info_frame.pack(fill="x", padx=10, pady=5)
    ttk.Label(info_frame, text=instructions, justify="left", font=("Arial", 8)).pack()
    
    root.mainloop()

if __name__ == "__main__":
    main()
