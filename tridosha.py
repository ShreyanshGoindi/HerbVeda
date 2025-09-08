from PyQt5 import QtCore, QtWidgets, QtGui
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

class tridoshaWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        layout = QtWidgets.QVBoxLayout()

        # Font
        font = QtGui.QFont()
        font.setFamily("Berlin Sans FB")
        
        self.setStyleSheet("font-size: 20px; color: rgb(0,70,0); background: transparent;")

        # title label
        title_label = QtWidgets.QLabel("Tridosha")
        title_label.setAlignment(QtCore.Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 50px; font-weight: bold; color: darkgreen; background: transparent;")
        title_label.setFont(font)
        layout.addSpacing(20)
        layout.addWidget(title_label)
        layout.addSpacing(20)

        # info
        sub_label = QtWidgets.QLabel("Tridosha defines the three fundamental energies or principles which govern the\nfunction of our bodies on the physical and emotional level. The three energies are known\nas vata, pitta, and kapha. Each individual has a unique balance of\nall three of these energies. Some people will be predominant in one while\nothers are a mixture of two or more.\n\nTo calculate your Tridosha, check the items you have in above average quantity:")
        sub_label.setAlignment(QtCore.Qt.AlignCenter)
        sub_label.setStyleSheet("font-size: 20px; color: rgb(0,70,0); background: transparent;")
        sub_label.setFont(font)
        layout.addWidget(sub_label)
        checkboxes_layout = QtWidgets.QHBoxLayout()

        # Content 
        self.vatta=["Sour Food","Aachar","Lemon","Khatai","Butter Milk","Spicy food","Chips","Coffee"]
        self.pitta=["Ginger","Tulsi","Garam Masala","Black Pepper","Dry Fruit excess","Fried Food"]
        self.kaph=["Fridge Cold Water","Ice cream","Gulkand ","Ghee","Sauf","Plain milk","Cucumber"]

        # Left column
        left_column = QtWidgets.QVBoxLayout()
        self.vatta_checkboxes = []  
        for i in range(len(self.vatta)):
            checkbox = QtWidgets.QCheckBox(self.vatta[i])
            checkbox.setStyleSheet("font-size: 20px; color: rgb(0,70,0); border: 2px solid darkgreen; border-radius: 7px; background: transparent; background-color: rgba(0, 255, 0, 0.303);")
            checkbox.setFont(font)
            left_column.addWidget(checkbox)
            layout.addSpacing(10)
            self.vatta_checkboxes.append(checkbox) 
            checkbox.stateChanged.connect(self.vatta_checkbox_clicked)
        checkboxes_layout.addLayout(left_column)

        # Middle column
        middle_column = QtWidgets.QVBoxLayout()
        self.pitta_checkboxes = [] 
        for i in range(len(self.pitta)):
            checkbox = QtWidgets.QCheckBox(self.pitta[i])
            checkbox.setStyleSheet("font-size: 20px; color: rgb(0,70,0); border: 2px solid darkgreen; border-radius: 7px; background: transparent; background-color: rgba(0, 255, 0, 0.303);")
            checkbox.setFont(font)
            middle_column.addWidget(checkbox)
            self.pitta_checkboxes.append(checkbox)  
            checkbox.stateChanged.connect(self.pitta_checkbox_clicked)
        checkboxes_layout.addLayout(middle_column)

        # Right column
        right_column = QtWidgets.QVBoxLayout()
        self.kaph_checkboxes = []  
        for i in range(len(self.kaph)):
            checkbox = QtWidgets.QCheckBox(self.kaph[i])
            checkbox.setStyleSheet("font-size: 20px; color: rgb(0,70,0); border: 2px solid darkgreen; border-radius: 7px; background: transparent; background-color: rgba(0, 255, 0, 0.303);")
            checkbox.setFont(font)
            right_column.addWidget(checkbox)
            self.kaph_checkboxes.append(checkbox) 
            checkbox.stateChanged.connect(self.kaph_checkbox_clicked)
        checkboxes_layout.addLayout(right_column)

        layout.addLayout(checkboxes_layout)

        # Check button
        check_button = QtWidgets.QPushButton("Check")
        button_style = (
            "QPushButton {"
            "    background: rgba(40, 190, 40, 0.6); /* Semi-transparent green background */"
            "    color: #FFFFFF; /* White text color */" 
            "    font-size: 35px;"
            "    font-family: 'Berlin Sans FB', sans-serif; /* Using Berlin Sans FB font */"
           "}"
            "QPushButton:hover {"
            "    background: rgba(40, 190, 40, 1); /* more opaque on hover */"
            "}"
        )
        check_button.setStyleSheet(button_style)
        check_button.clicked.connect(self.show_pie_chart)

        layout.addSpacing(50)
        layout.addWidget(check_button)
        layout.setContentsMargins(200,30,200,30)
        layout.addStretch(1)

        self.setLayout(layout)
    
        self.v,self.p,self.k=0,0,0

    def vatta_checkbox_clicked(self):
        self.checked=[]
        for checkbox in self.vatta_checkboxes:
            if checkbox.isChecked():
                self.v+=1

    def pitta_checkbox_clicked(self):
        for checkbox in self.pitta_checkboxes:
            if checkbox.isChecked():
                self.p+=1

    def kaph_checkbox_clicked(self):
        for checkbox in self.kaph_checkboxes:
            if checkbox.isChecked():
                self.k+=1

    def show_pie_chart(self):
        labels = 'Pitta', 'Kaph', 'Vatta'
        sizes = [self.p, self.k, self.v]
        colors = ['red', 'blue', 'green']

        fig, ax = plt.subplots()
        ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%')
        ax.axis('equal')

        dialog = QtWidgets.QDialog(self)
        dialog.setWindowTitle("Tridosh Chart")
        dialog_layout = QtWidgets.QVBoxLayout()
        figure_canvas = FigureCanvas(fig)
        dialog_layout.addWidget(figure_canvas)
        dialog.setLayout(dialog_layout)

        dialog.exec_()


if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    window = tridoshaWidget()
    window.setWindowTitle("tridosha")
    window.show()
    app.exec_()
