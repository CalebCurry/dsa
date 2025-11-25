from enum import Enum

class Position:
    def __init__(self, pan, tilt, zoom):
        self.pan = pan
        self.tilt = tilt
        self.zoom = zoom
    
    def __str__(self):
        return self.log()

    def log(self):
        return f"{self.pan}, {self.tilt}, {self.zoom}"
    
    def __eq__(self, other):
        return ( self.pan == other.pan and 
        self.tilt == other.tilt and 
        self.zoom == other.zoom )
      
    __hash__ = None # type: ignore


class Camera:
    def __init__(self, serial_number, position, camera_type):
        self.serial_number = serial_number
        self.position = position
        self.camera_type = camera_type

    class CameraType(Enum):
        PTZ = 0
        EPTZ = 1
        STATIONARY = 2

    def __str__(self):
        return self.log()

    def log(self):
        return f"{self.serial_number} {self.camera_type.name.lower()} {self.position.log()}"
    
    def __eq__(self, other):
        return ( self.serial_number == other.serial_number and 
                self.camera_type == other.camera_type and 
                self.position == other.position )
    
    __hash__ = None # type: ignore


camera1 = Camera("abc123", Position(1, 2, 3), Camera.CameraType.EPTZ)
camera2 = Camera("abc123", Position(1, 2, 3), Camera.CameraType.EPTZ)

print(camera1 == camera2)

print(hex(id(camera1)), hex(id(camera2)))
