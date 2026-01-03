"""
Dark Coder Theme - Anki Add-on
Custom dark theme for Anki with a modern coder-style design
"""

from aqt import mw, gui_hooks
from aqt.webview import WebContent
from aqt.qt import QApplication
import os

# Get add-on directory
ADDON_DIR = os.path.dirname(__file__)

def inject_theme(web_content: WebContent, context) -> None:
    """Inject CSS and JavaScript for dark theme"""
    addon_package = mw.addonManager.addonFromModule(__name__)
    
    # Inject CSS
    css_path = f"/_addons/{addon_package}/web/theme.css"
    web_content.css.append(css_path)
    
    # Inject JavaScript
    js_path = f"/_addons/{addon_package}/web/theme.js"
    web_content.js.append(js_path)

def apply_qt_styles():
    """Apply dark theme to Qt widgets"""
    dark_stylesheet = """
    /* Main Window */
    QMainWindow {
        background-color: #1e1e1e;
        color: #d4d4d4;
    }
    
    /* Menu Bar */
    QMenuBar {
        background-color: #252526;
        color: #cccccc;
        border-bottom: 1px solid #3e3e42;
    }
    
    QMenuBar::item {
        background-color: transparent;
        padding: 4px 8px;
    }
    
    QMenuBar::item:selected {
        background-color: #2a2d2e;
    }
    
    QMenu {
        background-color: #252526;
        color: #cccccc;
        border: 1px solid #3e3e42;
    }
    
    QMenu::item:selected {
        background-color: #094771;
    }
    
    /* Toolbar */
    QToolBar {
        background-color: #2d2d30;
        border: none;
        spacing: 3px;
    }
    
    QToolButton {
        background-color: transparent;
        color: #cccccc;
        border: 1px solid transparent;
        border-radius: 3px;
        padding: 4px;
    }
    
    QToolButton:hover {
        background-color: #3e3e42;
        border: 1px solid #007acc;
    }
    
    QToolButton:pressed {
        background-color: #094771;
    }
    
    /* Buttons */
    QPushButton {
        background-color: #0e639c;
        color: #ffffff;
        border: 1px solid #007acc;
        border-radius: 3px;
        padding: 5px 15px;
        min-height: 20px;
    }
    
    QPushButton:hover {
        background-color: #1177bb;
        border: 1px solid #1a8cd8;
    }
    
    QPushButton:pressed {
        background-color: #094771;
    }
    
    QPushButton:disabled {
        background-color: #3e3e42;
        color: #6e6e6e;
        border: 1px solid #3e3e42;
    }
    
    /* Line Edit */
    QLineEdit {
        background-color: #3c3c3c;
        color: #cccccc;
        border: 1px solid #3e3e42;
        border-radius: 3px;
        padding: 4px;
        selection-background-color: #094771;
    }
    
    QLineEdit:focus {
        border: 1px solid #007acc;
    }
    
    /* Text Edit */
    QTextEdit {
        background-color: #1e1e1e;
        color: #d4d4d4;
        border: 1px solid #3e3e42;
        selection-background-color: #094771;
    }
    
    /* List Widget */
    QListWidget {
        background-color: #252526;
        color: #cccccc;
        border: 1px solid #3e3e42;
        outline: none;
    }
    
    QListWidget::item {
        padding: 4px;
    }
    
    QListWidget::item:selected {
        background-color: #094771;
        color: #ffffff;
    }
    
    QListWidget::item:hover {
        background-color: #2a2d2e;
    }
    
    /* Tree Widget */
    QTreeWidget {
        background-color: #252526;
        color: #cccccc;
        border: 1px solid #3e3e42;
        alternate-background-color: #2a2d2e;
    }
    
    QTreeWidget::item {
        padding: 2px;
    }
    
    QTreeWidget::item:selected {
        background-color: #094771;
        color: #ffffff;
    }
    
    QTreeWidget::item:hover {
        background-color: #2a2d2e;
    }
    
    /* Scrollbar */
    QScrollBar:vertical {
        background-color: #1e1e1e;
        width: 12px;
        border: none;
    }
    
    QScrollBar::handle:vertical {
        background-color: #424242;
        min-height: 20px;
        border-radius: 6px;
    }
    
    QScrollBar::handle:vertical:hover {
        background-color: #4e4e4e;
    }
    
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
        height: 0px;
    }
    
    QScrollBar:horizontal {
        background-color: #1e1e1e;
        height: 12px;
        border: none;
    }
    
    QScrollBar::handle:horizontal {
        background-color: #424242;
        min-width: 20px;
        border-radius: 6px;
    }
    
    QScrollBar::handle:horizontal:hover {
        background-color: #4e4e4e;
    }
    
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
        width: 0px;
    }
    
    /* Tab Widget */
    QTabWidget::pane {
        background-color: #1e1e1e;
        border: 1px solid #3e3e42;
    }
    
    QTabBar::tab {
        background-color: #2d2d30;
        color: #cccccc;
        border: 1px solid #3e3e42;
        padding: 6px 12px;
        margin-right: 2px;
    }
    
    QTabBar::tab:selected {
        background-color: #1e1e1e;
        border-bottom: 2px solid #007acc;
    }
    
    QTabBar::tab:hover {
        background-color: #3e3e42;
    }
    
    /* ComboBox */
    QComboBox {
        background-color: #3c3c3c;
        color: #cccccc;
        border: 1px solid #3e3e42;
        border-radius: 3px;
        padding: 4px;
    }
    
    QComboBox:hover {
        border: 1px solid #007acc;
    }
    
    QComboBox::drop-down {
        border: none;
    }
    
    QComboBox QAbstractItemView {
        background-color: #252526;
        color: #cccccc;
        border: 1px solid #3e3e42;
        selection-background-color: #094771;
    }
    
    /* CheckBox & RadioButton */
    QCheckBox, QRadioButton {
        color: #cccccc;
    }
    
    QCheckBox::indicator, QRadioButton::indicator {
        background-color: #3c3c3c;
        border: 1px solid #3e3e42;
        border-radius: 2px;
    }
    
    QCheckBox::indicator:checked {
        background-color: #007acc;
        border: 1px solid #007acc;
    }
    
    QRadioButton::indicator:checked {
        background-color: #007acc;
        border: 1px solid #007acc;
        border-radius: 7px;
    }
    
    /* Progress Bar */
    QProgressBar {
        background-color: #3c3c3c;
        border: 1px solid #3e3e42;
        border-radius: 3px;
        text-align: center;
        color: #cccccc;
    }
    
    QProgressBar::chunk {
        background-color: #007acc;
        border-radius: 2px;
    }
    
    /* Dialog */
    QDialog {
        background-color: #1e1e1e;
        color: #d4d4d4;
    }
    
    /* Label */
    QLabel {
        color: #cccccc;
    }
    
    /* SpinBox */
    QSpinBox, QDoubleSpinBox {
        background-color: #3c3c3c;
        color: #cccccc;
        border: 1px solid #3e3e42;
        border-radius: 3px;
        padding: 4px;
    }
    
    QSpinBox:focus, QDoubleSpinBox:focus {
        border: 1px solid #007acc;
    }
    """
    
    app = QApplication.instance()
    if app:
        app.setStyleSheet(dark_stylesheet)

def setup_addon():
    """Setup the add-on"""
    # Register web exports
    mw.addonManager.setWebExports(__name__, r"web/.*(css|js)")
    
    # Hook into webview content
    gui_hooks.webview_will_set_content.append(inject_theme)
    
    # Apply Qt styles after main window is loaded
    if mw:
        apply_qt_styles()

# Initialize when Anki loads
setup_addon()

