# Sony FR7 PTZ Camera Controller

A Windows desktop application for controlling Sony ILME-FR7/FR7K PTZ cameras via VISCA over IP protocol. Designed specifically to solve pan/tilt control issues when cameras are mounted sideways for vertical video production.

## Features

- **Intuitive GUI Controls**: Visual directional pad with click-and-hold operation
- **Keyboard Shortcuts**: WASD movement controls with diagonal support
- **Rotation Mode**: Automatic control remapping for 90° rotated camera mounts
- **Variable Speed Control**: Adjustable pan and tilt speeds (1-24 range)
- **Real-time Communication**: Direct VISCA over IP protocol communication
- **Home Position**: One-click return to camera center position
- **Connection Status**: Visual feedback for camera connectivity

## Problem Solved

When shooting vertical video (9:16) with a sideways-mounted Sony FR7 camera, the pan/tilt controls don't match the final rotated video output. This application automatically remaps the controls so that:

- **Up/Down movements** correspond to the correct directions in your vertical video
- **Left/Right movements** correspond to the correct directions in your vertical video
- **Diagonal movements** work intuitively with the rotated orientation

## Requirements

- **Python 3.6+** 
- **Sony ILME-FR7 or ILME-FR7K camera**
- **Network connection** between computer and camera
- **Windows OS** (tested on Windows 10/11)

### Python Libraries Used
- `tkinter` (included with Python)
- `socket` (included with Python)
- `struct` (included with Python)
- `threading` (included with Python)

## Installation

1. **Download Python**: Install Python 3.6 or later from [python.org](https://python.org)

2. **Download the application**:
   ```bash
   git clone <repository-url>
   # or download fr7_controller.py directly
   ```

3. **Run the application**:
   ```bash
   python fr7_controller.py
   ```

## Camera Setup

### Enable VISCA over IP on Sony FR7

1. Set **SETUP switch 3** on the camera to **ON** position
2. Power cycle the camera to apply the setting
3. Configure camera network settings via camera menu or setup software
4. Note the camera's IP address (default port: 52381)

### Network Configuration

Ensure your computer and camera are on the same network segment. The camera uses:
- **Protocol**: UDP
- **Port**: 52381
- **Format**: VISCA over IP packets

## Usage

### Basic Operation

1. **Launch the application**
2. **Enter camera IP address** in the connection field
3. **Click "Connect"** - wait for green "Connected" status
4. **Select orientation mode**:
   - **Normal**: For horizontally mounted cameras
   - **Rotated 90°**: For sideways mounted cameras (vertical video)
5. **Adjust speeds** using the sliders (1-24 range)
6. **Control the camera** using buttons or keyboard

### Control Methods

#### GUI Buttons
- **Main directions**: Large UP/DOWN/LEFT/RIGHT buttons
- **Diagonal movements**: Corner buttons (↖↗↙↘)
- **Stop movement**: Red STOP button in center
- **Home position**: Returns camera to center
- **Click and hold** buttons for continuous movement

#### Keyboard Controls
```
W, A, S, D    - Up, Left, Down, Right
Q, E, Z, C    - Up-Left, Up-Right, Down-Left, Down-Right
Any key release - Stop movement
```

#### Speed Controls
- **Pan Speed**: 1 (slowest) to 24 (fastest)
- **Tilt Speed**: 1 (slowest) to 24 (fastest)
- Speeds can be adjusted independently

## Rotation Mode Details

### Normal Mode (Horizontal Mount)
- Up → Tilt Up
- Down → Tilt Down  
- Left → Pan Left
- Right → Pan Right

### Rotated 90° Mode (Vertical Mount)
- Up → Pan Right *(matches vertical video up)*
- Down → Pan Left *(matches vertical video down)*
- Left → Tilt Up *(matches vertical video left)*
- Right → Tilt Down *(matches vertical video right)*

## Troubleshooting

### Connection Issues
- **Check camera IP address** - verify in camera menu
- **Ensure same network** - computer and camera must be on same subnet
- **Check SETUP switch 3** - must be ON for VISCA over IP
- **Firewall settings** - ensure UDP port 52381 is not blocked
- **Camera power cycle** - restart camera after changing SETUP switch

### Movement Issues
- **Wrong orientation** - toggle between Normal/Rotated modes
- **Slow response** - increase pan/tilt speed values
- **Erratic movement** - check network stability
- **Commands not working** - verify camera model compatibility

### Camera Compatibility
This application is specifically designed for:
- Sony ILME-FR7
- Sony ILME-FR7K
- Cameras running Software Version 2.00 or later

## Technical Details

### VISCA Commands Used
- **Pan/Tilt Drive**: `8x 01 06 01 vv ww pp qq FF`
- **Stop Movement**: `8x 01 06 01 vv ww 03 03 FF`
- **Home Position**: `8x 01 06 04 FF`
- **Power Inquiry**: `8x 09 04 00 FF` (connection test)

### Network Protocol
- **Transport**: UDP
- **Packet Format**: VISCA over IP with 8-byte header
- **Sequence Numbering**: Auto-incrementing for packet tracking
- **Port**: 52381 (standard VISCA over IP port)

## Contributing

Contributions are welcome! Please feel free to submit issues and enhancement requests.

## License

This project is provided as-is for educational and practical use. Please respect Sony's VISCA protocol licensing terms.

## Support

For issues related to:
- **Camera setup**: Consult Sony FR7 documentation
- **Network configuration**: Check your network administrator
- **Application bugs**: Create an issue in this repository

## Acknowledgments

- Based on Sony VISCA Command List Software Version 2.00
- Designed for content creators using vertical video formats
- Inspired by the need for intuitive PTZ control in modern video production
