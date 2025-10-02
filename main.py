import sys
from PyQt6.QtWidgets import QApplication, QLabel, QWidget, QGridLayout, QComboBox, QLineEdit, QPushButton


class SpeedCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Speed Calculator")
        grid = QGridLayout()

        # Create widgets
        distance_label = QLabel("Distance:")
        self.distance_line_edit = QLineEdit()
        self.combo = QComboBox()
        self.combo.addItems(["Imperial (miles)", "Metric (kms)"])
        hours_label = QLabel("Time(Hours):")
        self.hours_line_edit = QLineEdit()
        calculate_button = QPushButton("Calculate")
        calculate_button.clicked.connect(self.calculate_avg)
        self.output_label = QLabel("")

        # Add widgets to grid
        grid.addWidget(distance_label, 0, 0)
        grid.addWidget(self.distance_line_edit, 0, 1)
        grid.addWidget(self.combo, 0, 2)
        grid.addWidget(hours_label, 1, 0)
        grid.addWidget(self.hours_line_edit, 1, 1)
        grid.addWidget(calculate_button, 2, 1)
        grid.addWidget(self.output_label, 3, 0, 1, 2)

        # Set grid layout
        self.setLayout(grid)

    def calculate_avg(self):
        # Get user input distance and hours
        distance = float(self.distance_line_edit.text())
        hours = float(self.hours_line_edit.text())
        # Calculate average speed
        avg_speed = distance / hours

        # Set units based on input value from combo box
        if self.combo.currentText() == 'Imperial (miles)':
            speed_unit = "mph"
        if self.combo.currentText() == 'Metric (kms)':
            speed_unit = "kmph"

        # Define output label displayed
        self.output_label.setText(f"Average Speed: {avg_speed} {speed_unit}")


app = QApplication(sys.argv)
speed_calculator = SpeedCalculator()
speed_calculator.show()
sys.exit(app.exec())
