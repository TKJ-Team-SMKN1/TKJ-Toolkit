from PyQt6.QtWidgets import (
    QFormLayout,
    QGroupBox,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from IPv6 import (
    get_network_address,
    get_total_addresses,
    get_usable_hosts,
    validate_cidr,
    validate_ip,
)


class IPv6Calculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("TKJ Toolkit - IPv6 Calculator")
        self.setMinimumWidth(500)
        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout()

        title = QLabel("TKJ Toolkit")
        title.setStyleSheet("font-size: 24px; font-weight: bold;")

        subtitle = QLabel("IPv6 Calculator")
        subtitle.setStyleSheet("font-size: 16px;")

        input_box = QGroupBox("Input")
        input_layout = QFormLayout()

        self.ip_input = QLineEdit()
        self.ip_input.setPlaceholderText("2001:db8::1")
        input_layout.addRow("IP Address:", self.ip_input)

        self.cidr_input = QLineEdit()
        self.cidr_input.setPlaceholderText("/64")
        input_layout.addRow("CIDR:", self.cidr_input)

        input_box.setLayout(input_layout)

        self.calculate_button = QPushButton("Calculate")
        self.calculate_button.clicked.connect(self.calculate)
        self.ip_input.returnPressed.connect(self.calculate)
        self.cidr_input.returnPressed.connect(self.calculate)

        result_box = QGroupBox("Result")
        result_layout = QFormLayout()
        self.result_labels = {}

        results = [
            ("IP Address", "ip"),
            ("CIDR", "cidr"),
            ("Network Address", "network"),
            ("First Usable Host", "first"),
            ("Last Usable Host", "last"),
            ("Usable Hosts", "usable"),
            ("Total Addresses", "total"),
        ]

        for label_text, key in results:
            value = QLabel("-")
            value.setStyleSheet("font-weight: bold;")
            result_layout.addRow(f"{label_text}:", value)
            self.result_labels[key] = value

        result_box.setLayout(result_layout)

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)
        main_layout.addWidget(input_box)
        main_layout.addWidget(self.calculate_button)
        main_layout.addWidget(result_box)
        self.setLayout(main_layout)

    def calculate(self):
        try:
            ip = validate_ip(self.ip_input.text())
            cidr = validate_cidr(self.cidr_input.text())

            network = get_network_address(ip, cidr)
            hosts = get_usable_hosts(ip, cidr)
            total = get_total_addresses(ip, cidr)

            self.result_labels["ip"].setText(ip)
            self.result_labels["cidr"].setText(f"/{cidr}")
            self.result_labels["network"].setText(network)
            self.result_labels["first"].setText(hosts["first"])
            self.result_labels["last"].setText(hosts["last"])
            self.result_labels["usable"].setText(str(hosts["usable"]))
            self.result_labels["total"].setText(str(total))

        except ValueError as error:
            QMessageBox.warning(
                self,
                "Invalid Input",
                str(error),
            )
