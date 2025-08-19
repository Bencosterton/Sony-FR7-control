# Sony FR7 PTZ Camera Controller

A Windows desktop application for controlling Sony ILME-FR7/FR7K PTZ cameras via VISCA over IP protocol. Designed specifically to solve pan/tilt control issues when cameras are mounted sideways for vertical video production.

<img width="502" height="632" alt="image" src="https://github.com/user-attachments/assets/d2a943b9-3d20-4ce5-9a9a-06bbe2a5acc2" />


## Features

- **GUI Controls**: Visual directional pad with click-and-hold operation
- **Keyboard Shortcuts**: WASD movement controls with diagonal support
- **Rotation Mode**: Automatic control remapping for 90° rotated camera mounts
- **Variable Speed Control**: Adjustable pan and tilt speeds (1-24 range)
- **Real-time Communication**: Direct VISCA over IP protocol communication
- **Home Position**: One-click return to camera center position
- **Connection Status**: Visual feedback for camera connectivity


## Requirements

- **Python 3.6+** 
- **Sony ILME-FR7 or ILME-FR7K camera**
- **Network connection** between computer and camera
- **Windows OS** (tested on Windows 10/11)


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

## License

This project is provided as-is for educational and practical use. Please respect Sony's VISCA protocol licensing terms.
