import sys
import psutil
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel, QVBoxLayout,
    QWidget, QTableWidget, QTableWidgetItem, QHeaderView
)
from PyQt5.QtCore import QTimer

def bytes_to_mb(bytes_val):
    return round(bytes_val / (1024 * 1024), 2)

class BandwidthManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Bandwidth Management")
        self.setGeometry(200, 200, 800, 500)

        # Layout
        layout = QVBoxLayout()

        # Total usage label
        self.usage_label = QLabel("Total Network Usage: Sent 0 MB | Recv 0 MB")
        layout.addWidget(self.usage_label)

        # Table for per-process usage (approximate)
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["PID", "Process", "Connections", "Status"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)

        # Main widget
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        # Timers for updates
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_usage)
        self.timer.start(2000)  # every 2 sec

    def update_usage(self):
        # Get total system network usage
        net_io = psutil.net_io_counters()
        sent = bytes_to_mb(net_io.bytes_sent)
        recv = bytes_to_mb(net_io.bytes_recv)
        self.usage_label.setText(f"Total Network Usage: Sent {sent} MB | Recv {recv} MB")

        # Update process table
        self.update_process_usage()

    def update_process_usage(self):
        processes = []
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                conns = proc.connections(kind="inet")
                if conns:
                    processes.append((proc.info['pid'], proc.info['name'], len(conns)))
            except (psutil.AccessDenied, psutil.NoSuchProcess):
                continue

        self.table.setRowCount(len(processes))
        for row, (pid, name, conn_count) in enumerate(processes):
            self.table.setItem(row, 0, QTableWidgetItem(str(pid)))
            self.table.setItem(row, 1, QTableWidgetItem(name))
            self.table.setItem(row, 2, QTableWidgetItem(str(conn_count)))
            self.table.setItem(row, 3, QTableWidgetItem("Active" if conn_count > 0 else "Idle"))

def run_gui():
    app = QApplication(sys.argv)
    window = BandwidthManager()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    run_gui()
