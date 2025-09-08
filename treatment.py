from PyQt5 import QtCore, QtWidgets, QtGui

class TreatmentWidget(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # Create a vertical layout for the page
        layout = QtWidgets.QVBoxLayout()

        # Font
        font = QtGui.QFont()
        font.setFamily("Berlin Sans FB")

        self.setStyleSheet("font-size: 20px; color: rgb(0,70,0); background: transparent;")

        # title label
        title_label = QtWidgets.QLabel("Treatment")
        title_label.setAlignment(QtCore.Qt.AlignCenter)
        title_label.setStyleSheet("font-size: 50px; font-weight: bold; color: darkgreen; background: transparent;")
        title_label.setFont(font)
        layout.addSpacing(20)
        layout.addWidget(title_label)
        layout.addSpacing(50)

        # Create two columns for options (10 options in each column)
        options_layout = QtWidgets.QHBoxLayout()

        # Content-> Diseases & Treatments 
        diseases={"Skin Diseases":"Medicine: Arogyavati (After meal)\nHome Remedy: Neem, Aloe Vera", "Kidney Diseases":"Medicine: Trighanvati\nHome Remedy: Gokhru", "Eye Problems":"Medicine: Saumya eye drop\nHome Remedy: Triphla eye wash, Tratak",
                   "Body Ache":"Medicine: Peedantakvati\nHome Remedy: Ashwagandha", "Cough & Cold":"Medicine: Divyapey\nHome Remedy: Giloy, Tulsi", "High BP":"Medicine: Muktavati\nHome Remdy: Lauki Soup", "Low BP":"Medicine: AshwashilaHome Remedy: Khajoor ",
                     "Thyroid":"Medicine: ThyrogritHome Remedy: Dhania Balls Water", "Heart Problems":"Medicine: Hridyamrit\nHome Remedy: Arjun ki chal + cinnamon (together)", "Sprain":"Medicine: Peedanil spray (to be applied) \nHome Remedy: Milk + Haldi + Shilajit (together)",
                       "Weakness":"Medicine: Chandraprbhavati\nHome Remedy: Flax seeds", "Diabetes":"Medicine: Madhunashini (before meal), Madhugrit (after meal) \nHome Remedy: Cucumber + tomato + bitter gourd Juice", "Cholesterol":"Medicine: Lipidom\nHome Remedy: Lauki + Onion + Garlic Soup",
                         "Constipation":"Medicine: Maha triphaladi ghrita\nHome Remedy: Papaya, Anaar, Gulkand", "Acidity":"Medicine: Acidogrit\nHome Remedy: Apple cider vinegar, Boiled vegetables", "Stomach Ache":"Medicine: Kutaj ghanvati (before meal) \nHome Remedy: Sarvakalp Kwath",
                           "Fatty Liver":"Medicine: Livogrit (before meal), Livamrit (after meal) \nHome Remedy: Sarvakalp Kwath", "Syst":"Medicine: Systogrit, Curcumin\nHome Remedy: Godhanark", "COVID":"Medicine: Coronil, Anu Tel\nHome Remedy: Giloy, Tulsi, Ashwagandha ",
                             "Arthritis":"Medicine: Peedanil gold, Orthogrit\nHome Remedy: Ashwagandha, Flax Seeds, Vatarichurn "}

        # Left column
        left_column = QtWidgets.QVBoxLayout()
        for i in range(10):
            disease_name = list(diseases.keys())[i]
            disease_label = QtWidgets.QLabel(disease_name)
            disease_label.setStyleSheet("font-size: 20px; color: rgb(0,70,0); border: 2px solid darkgreen; border-radius: 7px; background: transparent; background-color: rgba(0, 255, 0, 0.303);")
            disease_label.setFont(font)
            disease_label.setAlignment(QtCore.Qt.AlignCenter)
            disease_label.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
            disease_label.mousePressEvent = lambda event, name=disease_name, treatment=diseases[disease_name]: self.show_message(name, treatment)
            left_column.addWidget(disease_label)
            left_column.addSpacing(10)
            left_column.addStretch(1)
        options_layout.addLayout(left_column)

        # Right column (similar to left)
        right_column = QtWidgets.QVBoxLayout()
        for i in range(10,20):
            disease_name = list(diseases.keys())[i]
            disease_label = QtWidgets.QLabel(disease_name)
            disease_label.setStyleSheet("font-size: 20px; color: rgb(0,70,0); border: 2px solid darkgreen; border-radius: 7px; background: transparent; background-color: rgba(0, 255, 0, 0.303);")
            disease_label.setFont(font)
            disease_label.setAlignment(QtCore.Qt.AlignCenter)
            disease_label.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
            disease_label.mousePressEvent = lambda event, name=disease_name, treatment=diseases[disease_name]: self.show_message(name, treatment)
            right_column.addWidget(disease_label)
            right_column.addSpacing(10)
            right_column.addStretch(1)
        options_layout.addLayout(right_column)

        layout.addLayout(options_layout)
        layout.setContentsMargins(200,30,200,0)
        layout.addStretch(1)
        self.setLayout(layout)

    def show_message(self, disease_name, treatment):
        # Show a message box with the treatment information
        msg_box = QtWidgets.QMessageBox()
        msg_box.setWindowTitle(f"Treatment Information for {disease_name}")
        font = QtGui.QFont()
        font.setPointSize(20)  
        msg_box.setFont(font)
        msg_box.setText(treatment)
        msg_box.exec_()

if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    window = TreatmentWidget()
    window.setWindowTitle("Treatment")
    window.show()
    app.exec_()
