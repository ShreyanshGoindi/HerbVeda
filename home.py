from PyQt5 import QtCore, QtWidgets, QtGui

class HomeWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # vertical layout 
        layout = QtWidgets.QVBoxLayout()

        # Font
        font = QtGui.QFont()
        font.setFamily("Berlin Sans FB")

        self.setStyleSheet("font-size: 20px; color: rgb(0,70,0); background: transparent;")

        # title label
        title_label = QtWidgets.QLabel("HerbVeda")
        title_label.setAlignment(QtCore.Qt.AlignCenter)  # Center-align the text
        title_label.setStyleSheet("font-size: 50px; font-weight: bold; color: darkgreen; background: transparent;")
        title_label.setFont(font)
        layout.addSpacing(20)
        layout.addWidget(title_label)
        layout.addSpacing(50)
        
        # Content-> labels (add more or modify as needed)
        label1 = QtWidgets.QLabel("<b>Weather Change:</b> <br>This Weather Change causes a wave of cough and cold spread among all the people in the Indian Subcontinent. <br>But Ayurveda has a soltion to keep your immunity guard up and healthy in this changing weather.<br>Add or increase the intake of Tulsi, Honey, Ginger, Giloy, Khajoor and Chyavanprash.<br>Golden Milk: or also called as Haldi Milk should be taken which keeps us warm from inside. <br>Citrus Fruits like, lemon, orange, or Vitamin C tablets should be done regularly<br>Remove or Decrease the intake of Cold Drinks, and ice creams.")        
        label2 = QtWidgets.QLabel("<b>Yoga Asanas:</b> <br>Yoga asanas are a gentle and effective way to improve overall fitness and well-being.<br>Asanas can help to improve flexibility, strength, balance, and coordination.<br>Asanas can also help to reduce stress, anxiety, and depression.<br>Yoga asanas can be practiced by people of all ages and fitness levels.<br>There are many different types of yoga asanas, so there is something for everyone to enjoy.")
        label3 = QtWidgets.QLabel("<b>Pressure points:</b> <br>Pressure points are used in Ayurveda to promote healing and balance in the body, mind, and spirit.<br>Pressure points are believed to be connected to energy channels, or meridians, that run throughout the body.<br>Applying pressure to pressure points can help to relieve pain, reduce stress, improve circulation, and boost the immune system.<br>Some of the most common pressure points used in Ayurveda are located on the hands, feet, and head.<br>There are many different ways to apply pressure to pressure points, including massage, acupressure, and acupuncture.")

        # Label style
        label1.setStyleSheet("font-size: 20px; color: rgb(0,70,0); background: transparent;")
        label1.setFont(font)
        label2.setStyleSheet("font-size: 20px; color: rgb(0,70,0); background: transparent;")
        label2.setFont(font)
        label3.setStyleSheet("font-size: 20px; color: rgb(0,70,0); background: transparent;")
        label3.setFont(font)

        layout.addWidget(label1)
        layout.addSpacing(10)
        layout.addWidget(label2)
        layout.addSpacing(10)
        layout.addWidget(label3)
        layout.addStretch(1)
        layout.setContentsMargins(30,30,30,0)
        self.setLayout(layout)

if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    window = HomeWidget()
    window.setWindowTitle("HerbVeda")
    window.show()
    app.exec_()