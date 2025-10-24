from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QWidget, QMainWindow, QVBoxLayout
from RobotGui.Gui.cameradisplay import CameraDisplay
from RobotGui.Gui.Coordinatesdisplay import CoordinatesDisplay
from PySide6.QtCore import Qt
from RobotGui.Core.Comm.client import setup
import paho.mqtt.client as mqtt


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setMinimumSize(640, 480)
        self.client = mqtt.Client()
        

        self.setCentralWidget(CentralWidget())

        self.show()

    def keyPressEvent(self, event: QKeyEvent) -> None:

        X = 0 
        Y = 0

        if event.key() == Qt.Key_Up:
            X = 1
        elif event.key()  == Qt.Key_Down:
            X = -1 
        elif event.key() == Qt.Key_Left:
            Y = -1 
        elif event.key() == Qt.key_Right:
            Y = 1     
        else :    
            super().keyPressEvent(event)
            return 
        
        message = f"Publishing X , Y :{X} , {Y}"
        self.client.publish('robot/movement' , message)

    

class CentralWidget(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)

        self._layout = QVBoxLayout(self)
        self._camera_widget = CameraDisplay()
        self._layout.addWidget(self._camera_widget)

        self._coordinates_widget = CoordinatesDisplay()
        setup(self._coordinates_widget.update_coordinates)
        self._layout.addWidget(self._coordinates_widget)