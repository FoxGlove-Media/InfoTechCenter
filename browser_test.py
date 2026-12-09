
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtCore import QUrl

app = QApplication([])

window = QMainWindow()
window.setWindowTitle("Google Maps Test")
window.resize(800, 600)

browser = QWebEngineView()
browser.setUrl(QUrl("https://www.google.com/maps"))

window.setCentralWidget(browser)
window.show()

app.exec()
