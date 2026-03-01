#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
L2 Quest Generator v1.0
Генератор квестов для сервера Lineage 2 (L2Script / L2s)
"""

import sys
import os
import re
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QFormLayout, QGridLayout, QLabel, QLineEdit, QSpinBox, QComboBox,
    QTextEdit, QPlainTextEdit, QPushButton, QCheckBox, QRadioButton,
    QTabWidget, QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView,
    QGroupBox, QScrollArea, QFrame, QListWidget, QMessageBox,
    QFileDialog, QSizePolicy, QStackedWidget, QStatusBar
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon

# ──────────────────────────────────────────────────────────────────────────────
APP_VERSION = "1.0"
APP_TITLE   = f"L2 Quest Generator"
# ──────────────────────────────────────────────────────────────────────────────

DARK_STYLE = """
* {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 13px;
    color: #c0caf5;
}
QMainWindow, QWidget {
    background-color: #16161e;
}
/* ── TABS ── */
QTabWidget::pane {
    border: 1px solid #2a2b3d;
    background-color: #1a1b2e;
    border-radius: 0 6px 6px 6px;
    margin-top: -1px;
}
QTabBar {
    background-color: transparent;
}
QTabBar::tab {
    background-color: #1e1f2e;
    color: #565f89;
    padding: 11px 24px;
    border: none;
    border-bottom: 2px solid transparent;
    margin-right: 2px;
    min-width: 110px;
}
QTabBar::tab:selected {
    color: #7aa2f7;
    border-bottom: 2px solid #7aa2f7;
    background-color: #1a1b2e;
    font-weight: bold;
}
QTabBar::tab:hover:!selected {
    color: #a9b1d6;
    background-color: #1e2030;
}
/* ── INPUTS ── */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QTextEdit, QPlainTextEdit {
    background-color: #1e2030;
    border: 1px solid #2a2b3d;
    border-radius: 5px;
    padding: 7px 10px;
    color: #c0caf5;
    selection-background-color: #364a82;
}
QLineEdit:focus, QSpinBox:focus, QComboBox:focus,
QTextEdit:focus, QPlainTextEdit:focus {
    border-color: #7aa2f7;
}
QSpinBox::up-button, QSpinBox::down-button {
    background-color: #2a2b3d;
    border: none;
    border-radius: 3px;
    width: 18px;
}
QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background-color: #364a82;
}
/* ── COMBOBOX ── */
QComboBox::drop-down { border: none; width: 24px; }
QComboBox QAbstractItemView {
    background-color: #1e2030;
    border: 1px solid #2a2b3d;
    selection-background-color: #364a82;
    outline: none;
}
/* ── BUTTONS ── */
QPushButton {
    background-color: #2a2b3d;
    color: #c0caf5;
    border: none;
    border-radius: 5px;
    padding: 8px 18px;
}
QPushButton:hover    { background-color: #364a82; }
QPushButton:pressed  { background-color: #2d3f6e; }
QPushButton#btnGenerate {
    background-color: #1a6b5c;
    color: #9ece6a;
    font-weight: bold;
    font-size: 15px;
    padding: 14px 60px;
    border-radius: 8px;
    border: 1px solid #2ac3a0;
    letter-spacing: 0.5px;
}
QPushButton#btnGenerate:hover { background-color: #1f8570; }
QPushButton#btnAdd {
    background-color: #1f3d2e;
    color: #9ece6a;
    padding: 6px 14px;
    border: 1px solid #2d5a42;
}
QPushButton#btnAdd:hover { background-color: #265040; }
QPushButton#btnRemove {
    background-color: #3d1f1f;
    color: #f7768e;
    padding: 6px 14px;
    border: 1px solid #5a2d2d;
}
QPushButton#btnRemove:hover { background-color: #502828; }
QPushButton#btnFolder {
    background-color: #1e2030;
    border: 1px solid #414868;
    padding: 8px 14px;
}
QPushButton#btnFolder:hover { background-color: #2a2b3d; }
/* ── TABLE ── */
QTableWidget {
    background-color: #1e2030;
    border: 1px solid #2a2b3d;
    border-radius: 5px;
    gridline-color: #2a2b3d;
    alternate-background-color: #1a1b2e;
}
QTableWidget::item { padding: 5px 8px; }
QTableWidget::item:selected { background-color: #364a82; color: #c0caf5; }
QHeaderView::section {
    background-color: #16161e;
    color: #7aa2f7;
    border: none;
    border-bottom: 1px solid #2a2b3d;
    border-right: 1px solid #2a2b3d;
    padding: 8px 10px;
    font-weight: bold;
}
/* ── GROUPBOX ── */
QGroupBox {
    border: 1px solid #2a2b3d;
    border-radius: 6px;
    margin-top: 14px;
    padding: 12px 8px 8px 8px;
    font-weight: bold;
    color: #7aa2f7;
}
QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 12px;
    padding: 0 6px;
    background-color: #16161e;
}
/* ── CHECKBOX / RADIO ── */
QCheckBox, QRadioButton { spacing: 8px; color: #c0caf5; }
QCheckBox::indicator, QRadioButton::indicator {
    width: 16px;
    height: 16px;
    border: 1px solid #414868;
    background-color: #1e2030;
}
QCheckBox::indicator { border-radius: 3px; }
QRadioButton::indicator { border-radius: 8px; }
QCheckBox::indicator:checked, QRadioButton::indicator:checked {
    background-color: #7aa2f7;
    border-color: #7aa2f7;
}
/* ── SCROLL ── */
QScrollBar:vertical {
    background: #1a1b2e; width: 8px; border-radius: 4px;
}
QScrollBar::handle:vertical {
    background: #414868; border-radius: 4px; min-height: 20px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QScrollBar:horizontal {
    background: #1a1b2e; height: 8px; border-radius: 4px;
}
QScrollBar::handle:horizontal {
    background: #414868; border-radius: 4px;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal { width: 0; }
/* ── LIST ── */
QListWidget {
    background-color: #1e2030;
    border: 1px solid #2a2b3d;
    border-radius: 5px;
    outline: none;
}
QListWidget::item {
    padding: 9px 12px;
    border-bottom: 1px solid #2a2b3d;
}
QListWidget::item:selected { background-color: #364a82; }
QListWidget::item:hover:!selected { background-color: #2a2b3d; }
/* ── STATUS BAR ── */
QStatusBar {
    background-color: #1e2030;
    border-top: 1px solid #2a2b3d;
    color: #565f89;
    padding: 4px 12px;
}
QStatusBar::item { border: none; }
/* ── MISC ── */
QFrame#separator {
    background-color: #2a2b3d;
    max-height: 1px; min-height: 1px;
}
QLabel#labelSection {
    color: #7aa2f7;
    font-size: 15px;
    font-weight: bold;
    padding: 2px 0;
}
QLabel#labelHint {
    color: #565f89;
    font-size: 11px;
}
QLabel#labelPath {
    color: #9ece6a;
    font-family: Consolas, monospace;
    font-size: 12px;
    padding: 3px;
}
"""


# ─────────────────────────── HELPERS ──────────────────────────────────────────

def section_label(text):
    lbl = QLabel(text)
    lbl.setObjectName("labelSection")
    return lbl

def hint_label(text):
    lbl = QLabel(text)
    lbl.setObjectName("labelHint")
    lbl.setWordWrap(True)
    return lbl

def separator():
    f = QFrame()
    f.setObjectName("separator")
    f.setFrameShape(QFrame.HLine)
    return f

def scrollable(widget):
    sa = QScrollArea()
    sa.setWidget(widget)
    sa.setWidgetResizable(True)
    sa.setFrameShape(QFrame.NoFrame)
    return sa

def table_buttons(parent_layout, add_cb, remove_cb):
    row = QHBoxLayout()
    btn_add = QPushButton("＋ Добавить")
    btn_add.setObjectName("btnAdd")
    btn_rem = QPushButton("✕ Удалить")
    btn_rem.setObjectName("btnRemove")
    btn_add.clicked.connect(add_cb)
    btn_rem.clicked.connect(remove_cb)
    row.addWidget(btn_add)
    row.addWidget(btn_rem)
    row.addStretch()
    parent_layout.addLayout(row)
    return btn_add, btn_rem

def make_table(headers, stretch_col=-1):
    tbl = QTableWidget(0, len(headers))
    tbl.setHorizontalHeaderLabels(headers)
    tbl.setAlternatingRowColors(True)
    tbl.setSelectionBehavior(QAbstractItemView.SelectRows)
    tbl.setEditTriggers(QAbstractItemView.DoubleClicked | QAbstractItemView.SelectedClicked)
    hdr = tbl.horizontalHeader()
    if stretch_col >= 0:
        hdr.setSectionResizeMode(stretch_col, QHeaderView.Stretch)
    else:
        hdr.setSectionResizeMode(QHeaderView.Stretch)
    return tbl

def remove_selected_rows(tbl):
    rows = sorted({i.row() for i in tbl.selectedItems()}, reverse=True)
    for r in rows:
        tbl.removeRow(r)

def tbl_get(tbl, row, col, default="0"):
    item = tbl.item(row, col)
    return item.text() if item else default


# ═══════════════════════════════════════════════════════════════════════════════
#  TAB 1 — GENERAL
# ═══════════════════════════════════════════════════════════════════════════════

class GeneralTab(QWidget):
    def __init__(self):
        super().__init__()
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(28, 22, 28, 22)
        root.setSpacing(14)

        root.addWidget(section_label("⚙  Основные настройки квеста"))
        root.addWidget(separator())

        # ── ID + Name ──────────────────────────────────────────────────────────
        grp_id = QGroupBox("Идентификация")
        fl_id = QFormLayout(grp_id)
        fl_id.setSpacing(10)
        fl_id.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)

        self.spin_id = QSpinBox()
        self.spin_id.setRange(10000, 99999)
        self.spin_id.setValue(10600)
        fl_id.addRow("ID квеста:", self.spin_id)

        self.edit_name = QLineEdit("MyQuest")
        self.edit_name.setPlaceholderText("Только латиница и цифры, без пробелов — напр. SlayTheOrcs")
        fl_id.addRow("Название (англ.):", self.edit_name)

        self._name_hint = hint_label("  → Файл: _10600_MyQuest.java")
        fl_id.addRow("", self._name_hint)
        self.spin_id.valueChanged.connect(self._update_hint)
        self.edit_name.textChanged.connect(self._update_hint)

        root.addWidget(grp_id)

        # ── Two columns ────────────────────────────────────────────────────────
        cols = QHBoxLayout()
        cols.setSpacing(14)

        # Left: party / repeat
        grp_type = QGroupBox("Тип квеста")
        fl_t = QFormLayout(grp_type)
        fl_t.setSpacing(10)

        self.combo_party = QComboBox()
        self.combo_party.addItems([
            "PARTY_NONE  — Соло",
            "PARTY_ONE   — Один участник группы",
            "PARTY_ALL   — Вся группа",
            "COMMAND_CHANNEL  — Командный канал",
        ])
        fl_t.addRow("Участники:", self.combo_party)

        self.combo_repeat = QComboBox()
        self.combo_repeat.addItems([
            "ONETIME     — Одноразовый",
            "REPEATABLE  — Повторяемый",
            "DAILY       — Ежедневный",
        ])
        fl_t.addRow("Повтор:", self.combo_repeat)
        cols.addWidget(grp_type)

        # Right: level + race
        grp_cond = QGroupBox("Условия начала")
        fl_c = QFormLayout(grp_cond)
        fl_c.setSpacing(10)

        lvl_row = QHBoxLayout()
        self.spin_min_lvl = QSpinBox(); self.spin_min_lvl.setRange(1, 85); self.spin_min_lvl.setValue(1)
        self.spin_max_lvl = QSpinBox(); self.spin_max_lvl.setRange(0, 85); self.spin_max_lvl.setValue(0)
        lvl_row.addWidget(QLabel("от")); lvl_row.addWidget(self.spin_min_lvl)
        lvl_row.addWidget(QLabel("до")); lvl_row.addWidget(self.spin_max_lvl)
        lvl_row.addWidget(hint_label("(0 = без ограничения)"))
        fl_c.addRow("Уровень:", lvl_row)

        self.cb_all_races = QCheckBox("Все расы (без ограничений)")
        self.cb_all_races.setChecked(True)
        fl_c.addRow("Раса:", self.cb_all_races)

        race_grid = QGridLayout()
        self.race_checks = {}
        races = [("HUMAN","Человек"),("ELF","Эльф"),("DARKELF","Тёмный эльф"),
                 ("ORC","Орк"),("DWARF","Гном"),("KAMAEL","Камаэль")]
        for i, (key, label) in enumerate(races):
            cb = QCheckBox(label)
            cb.setEnabled(False)
            self.race_checks[key] = cb
            race_grid.addWidget(cb, i // 3, i % 3)
        fl_c.addRow("", race_grid)
        self.cb_all_races.stateChanged.connect(
            lambda s: [cb.setEnabled(s != Qt.Checked) for cb in self.race_checks.values()]
        )
        cols.addWidget(grp_cond)
        root.addLayout(cols)
        root.addStretch()

    def _update_hint(self):
        self._name_hint.setText(f"  → Файл: _{self.spin_id.value()}_{self.edit_name.text()}.java")

    def get_data(self):
        party_map  = ["PARTY_NONE", "PARTY_ONE", "PARTY_ALL", "COMMAND_CHANNEL"]
        repeat_map = ["ONETIME", "REPEATABLE", "DAILY"]
        return {
            "quest_id":    self.spin_id.value(),
            "quest_name":  self.edit_name.text().strip().replace(" ", ""),
            "party_type":  party_map[self.combo_party.currentIndex()],
            "repeat_type": repeat_map[self.combo_repeat.currentIndex()],
            "min_level":   self.spin_min_lvl.value(),
            "max_level":   self.spin_max_lvl.value(),
            "all_races":   self.cb_all_races.isChecked(),
            "races":       [k for k, cb in self.race_checks.items() if cb.isChecked()],
        }


# ═══════════════════════════════════════════════════════════════════════════════
#  TAB 2 — NPC
# ═══════════════════════════════════════════════════════════════════════════════

class NpcTab(QWidget):
    def __init__(self):
        super().__init__()
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(28, 22, 28, 22)
        root.setSpacing(14)

        root.addWidget(section_label("👤  Настройка NPC"))
        root.addWidget(separator())

        # Start NPC
        grp = QGroupBox("Главный NPC — выдаёт квест (Start NPC)")
        fl = QFormLayout(grp)
        fl.setSpacing(10)
        fl.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)

        self.spin_start_id = QSpinBox()
        self.spin_start_id.setRange(1, 999999)
        self.spin_start_id.setValue(30001)
        fl.addRow("ID NPC:", self.spin_start_id)

        self.edit_prefix = QLineEdit("npc")
        self.edit_prefix.setPlaceholderText("Используется в именах htm файлов — напр. gilbert")
        fl.addRow("Префикс для htm:", self.edit_prefix)

        self.edit_display = QLineEdit()
        self.edit_display.setPlaceholderText("Имя NPC в тексте диалогов — напр. Капитан Гильберт")
        fl.addRow("Имя в диалогах:", self.edit_display)

        root.addWidget(grp)
        root.addWidget(hint_label(
            "  Пример: prefix = 'gilbert', ID = 10600, файлы будут gilbert_q10600_01.htm, gilbert_q10600_02.htm ..."
        ))

        # Additional Talk NPCs
        grp2 = QGroupBox("Дополнительные NPC (только для разговора)")
        vl = QVBoxLayout(grp2)
        vl.setSpacing(8)

        table_buttons(vl, self._add_npc, lambda: remove_selected_rows(self.tbl_talk))

        self.tbl_talk = make_table(["ID NPC", "Префикс для htm", "Комментарий"], stretch_col=2)
        self.tbl_talk.setColumnWidth(0, 110)
        self.tbl_talk.setColumnWidth(1, 160)
        self.tbl_talk.setMinimumHeight(160)
        vl.addWidget(self.tbl_talk)

        root.addWidget(grp2)
        root.addStretch()

    def _add_npc(self):
        r = self.tbl_talk.rowCount()
        self.tbl_talk.insertRow(r)
        self.tbl_talk.setItem(r, 0, QTableWidgetItem("30002"))
        self.tbl_talk.setItem(r, 1, QTableWidgetItem("npc2"))
        self.tbl_talk.setItem(r, 2, QTableWidgetItem("Промежуточный NPC"))

    def get_data(self):
        talk = []
        for r in range(self.tbl_talk.rowCount()):
            talk.append({
                "id":     int(tbl_get(self.tbl_talk, r, 0) or 0),
                "prefix": tbl_get(self.tbl_talk, r, 1, "npc2"),
                "name":   tbl_get(self.tbl_talk, r, 2, ""),
            })
        return {
            "start_npc_id":   self.spin_start_id.value(),
            "start_npc_prefix": self.edit_prefix.text().strip() or "npc",
            "start_npc_name":   self.edit_display.text().strip(),
            "talk_npcs":        talk,
        }


# ═══════════════════════════════════════════════════════════════════════════════
#  TAB 3 — TASKS
# ═══════════════════════════════════════════════════════════════════════════════

class TasksTab(QWidget):
    def __init__(self):
        super().__init__()
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(28, 22, 28, 22)
        root.setSpacing(14)

        root.addWidget(section_label("⚔  Задание квеста"))
        root.addWidget(separator())

        # Type selector
        grp_type = QGroupBox("Тип задания")
        type_layout = QHBoxLayout(grp_type)
        type_layout.setSpacing(10)

        cards = [
            ("radioKillDrop",  "🗡 Убить мобов\n+ дроп предмета",    "Мобы роняют квест-предмет с шансом"),
            ("radioKillCount", "☠ Убить N мобов\n(счётчик убийств)", "Просто подсчёт убийств"),
            ("radioCollect",   "🎒 Принести предметы\nNPC",           "Игрок сам добывает предметы"),
            ("radioTalk",      "💬 Цепочка разговоров\nс NPC",        "Talk → Talk → reward"),
        ]
        for attr, label, tip in cards:
            rb = QRadioButton(label)
            rb.setToolTip(tip)
            rb.setStyleSheet(
                "QRadioButton { padding: 12px 10px; border: 1px solid #2a2b3d; border-radius: 6px; min-width: 150px; }"
                "QRadioButton:checked { border-color: #7aa2f7; background-color: #1e2030; color: #7aa2f7; font-weight: bold; }"
            )
            setattr(self, attr, rb)
            type_layout.addWidget(rb)
        self.radioKillDrop.setChecked(True)
        type_layout.addStretch()
        root.addWidget(grp_type)

        # Stacked pages
        self.stack = QStackedWidget()
        self.stack.addWidget(self._page_kill_drop())   # 0
        self.stack.addWidget(self._page_kill_count())  # 1
        self.stack.addWidget(self._page_collect())     # 2
        self.stack.addWidget(self._page_talk())        # 3
        root.addWidget(self.stack)

        self.radioKillDrop.toggled.connect( lambda c: c and self.stack.setCurrentIndex(0))
        self.radioKillCount.toggled.connect(lambda c: c and self.stack.setCurrentIndex(1))
        self.radioCollect.toggled.connect(  lambda c: c and self.stack.setCurrentIndex(2))
        self.radioTalk.toggled.connect(     lambda c: c and self.stack.setCurrentIndex(3))

    # ── Page: Kill Drop ────────────────────────────────────────────────────────
    def _page_kill_drop(self):
        w = QWidget()
        vl = QVBoxLayout(w)
        vl.setContentsMargins(0, 8, 0, 0)
        vl.addWidget(hint_label(
            "Укажите мобов, которых нужно убивать. При убийстве с указанным шансом выпадает квестовый предмет. "
            "Когда наберётся нужное количество — квест можно сдать NPC."
        ))
        vl.addSpacing(6)
        table_buttons(vl,
            lambda: self._add_row(self.tbl_kill_drop, ["20001","Моб","99001","60","1","10"]),
            lambda: remove_selected_rows(self.tbl_kill_drop)
        )
        self.tbl_kill_drop = make_table(
            ["ID моба", "Комментарий", "ID квест-предмета", "Шанс дропа %", "Штук за убийство", "Нужно всего"],
            stretch_col=1
        )
        self.tbl_kill_drop.setColumnWidth(0, 90)
        self.tbl_kill_drop.setColumnWidth(2, 140)
        self.tbl_kill_drop.setColumnWidth(3, 110)
        self.tbl_kill_drop.setColumnWidth(4, 120)
        self.tbl_kill_drop.setColumnWidth(5, 100)
        vl.addWidget(self.tbl_kill_drop)
        return w

    # ── Page: Kill Count ───────────────────────────────────────────────────────
    def _page_kill_count(self):
        w = QWidget()
        vl = QVBoxLayout(w)
        vl.setContentsMargins(0, 8, 0, 0)
        vl.addWidget(hint_label(
            "Убийства считаются счётчиком (без дропа предметов). "
            "В клиенте Lineage 2 можно видеть прогресс в журнале квестов."
        ))
        vl.addSpacing(6)
        table_buttons(vl,
            lambda: self._add_row(self.tbl_kill_count, ["20001", "Моб", "10"]),
            lambda: remove_selected_rows(self.tbl_kill_count)
        )
        self.tbl_kill_count = make_table(["ID моба", "Комментарий", "Нужно убить"], stretch_col=1)
        self.tbl_kill_count.setColumnWidth(0, 100)
        self.tbl_kill_count.setColumnWidth(2, 120)
        vl.addWidget(self.tbl_kill_count)

        grp = QGroupBox("Счётчик")
        fl = QFormLayout(grp)
        self.edit_kill_var = QLineEdit("kills")
        self.edit_kill_var.setPlaceholderText("Имя переменной (латиница)")
        fl.addRow("Имя переменной:", self.edit_kill_var)
        vl.addWidget(grp)
        return w

    # ── Page: Collect ──────────────────────────────────────────────────────────
    def _page_collect(self):
        w = QWidget()
        vl = QVBoxLayout(w)
        vl.setContentsMargins(0, 8, 0, 0)
        vl.addWidget(hint_label(
            "Игрок должен принести предметы NPC. Предметы уже должны быть у игрока в инвентаре "
            "(добыть самостоятельно, купить и т.д.)."
        ))
        vl.addSpacing(6)
        table_buttons(vl,
            lambda: self._add_row(self.tbl_collect, ["12345", "Предмет", "10"]),
            lambda: remove_selected_rows(self.tbl_collect)
        )
        self.tbl_collect = make_table(["ID предмета", "Комментарий", "Нужно штук"], stretch_col=1)
        self.tbl_collect.setColumnWidth(0, 110)
        self.tbl_collect.setColumnWidth(2, 110)
        vl.addWidget(self.tbl_collect)
        return w

    # ── Page: Talk ─────────────────────────────────────────────────────────────
    def _page_talk(self):
        w = QWidget()
        vl = QVBoxLayout(w)
        vl.setContentsMargins(0, 8, 0, 0)
        lbl = hint_label(
            "Квест типа «Поговорить с NPC». Добавьте нужных NPC на вкладке «NPC».\n"
            "Логику переходов между NPC настройте на вкладке «Диалоги»."
        )
        vl.addWidget(lbl)
        vl.addStretch()
        return w

    @staticmethod
    def _add_row(tbl, defaults):
        r = tbl.rowCount()
        tbl.insertRow(r)
        for c, val in enumerate(defaults):
            tbl.setItem(r, c, QTableWidgetItem(val))

    def get_data(self):
        if   self.radioKillDrop.isChecked():  qt = "KILL_DROP"
        elif self.radioKillCount.isChecked(): qt = "KILL_COUNT"
        elif self.radioCollect.isChecked():   qt = "COLLECT"
        else:                                  qt = "TALK"

        mobs_drop = []
        for r in range(self.tbl_kill_drop.rowCount()):
            mobs_drop.append({
                "mob_id":   int(tbl_get(self.tbl_kill_drop, r, 0) or 0),
                "comment":  tbl_get(self.tbl_kill_drop, r, 1, ""),
                "item_id":  int(tbl_get(self.tbl_kill_drop, r, 2) or 0),
                "chance":   int(tbl_get(self.tbl_kill_drop, r, 3) or 60),
                "count":    int(tbl_get(self.tbl_kill_drop, r, 4) or 1),
                "required": int(tbl_get(self.tbl_kill_drop, r, 5) or 10),
            })
        mobs_count = []
        for r in range(self.tbl_kill_count.rowCount()):
            mobs_count.append({
                "mob_id":   int(tbl_get(self.tbl_kill_count, r, 0) or 0),
                "comment":  tbl_get(self.tbl_kill_count, r, 1, ""),
                "required": int(tbl_get(self.tbl_kill_count, r, 2) or 10),
            })
        collect_items = []
        for r in range(self.tbl_collect.rowCount()):
            collect_items.append({
                "item_id":  int(tbl_get(self.tbl_collect, r, 0) or 0),
                "comment":  tbl_get(self.tbl_collect, r, 1, ""),
                "required": int(tbl_get(self.tbl_collect, r, 2) or 1),
            })
        return {
            "quest_type":    qt,
            "kill_var":      self.edit_kill_var.text().strip() or "kills",
            "mobs_drop":     mobs_drop,
            "mobs_count":    mobs_count,
            "collect_items": collect_items,
        }


# ═══════════════════════════════════════════════════════════════════════════════
#  TAB 4 — CHAIN
# ═══════════════════════════════════════════════════════════════════════════════

class ChainTab(QWidget):
    def __init__(self):
        super().__init__()
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(28, 22, 28, 22)
        root.setSpacing(14)

        root.addWidget(section_label("🔗  Цепочка квестов"))
        root.addWidget(separator())

        # Enable chain
        grp_enable = QGroupBox("Режим цепочки")
        fl_enable = QFormLayout(grp_enable)
        fl_enable.setSpacing(10)

        self.cb_chain_mode = QCheckBox("Создать цепочку квестов (несколько квестов подряд)")
        self.cb_chain_mode.setToolTip(
            "Если включено, будет создано несколько квестов.\n"
            "Каждый следующий квест автоматически стартует при завершении предыдущего."
        )
        fl_enable.addRow(self.cb_chain_mode)
        root.addWidget(grp_enable)

        # Chain table
        grp_chain = QGroupBox("Квесты в цепочке")
        vl_chain = QVBoxLayout(grp_chain)
        vl_chain.setSpacing(8)

        vl_chain.addWidget(hint_label(
            "Добавьте квесты в цепочку. Каждый квест будет автоматически завершаться при достижении цели\n"
            "и автоматически стартовать следующий. Первый квест берётся у NPC, остальные — автоматически."
        ))

        table_buttons(vl_chain,
            lambda: self._add_quest(),
            lambda: remove_selected_rows(self.tbl_chain)
        )

        self.tbl_chain = make_table([
            "ID квеста", "Название", "ID моба", "Нужно убить", "Авто-завершение", "Награда Adena", "Награда EXP"
        ])
        self.tbl_chain.setColumnWidth(0, 90)
        self.tbl_chain.setColumnWidth(1, 140)
        self.tbl_chain.setColumnWidth(2, 90)
        self.tbl_chain.setColumnWidth(3, 100)
        self.tbl_chain.setColumnWidth(4, 130)
        self.tbl_chain.setColumnWidth(5, 120)
        self.tbl_chain.setColumnWidth(6, 110)
        vl_chain.addWidget(self.tbl_chain)

        root.addWidget(grp_chain)

        # Info
        grp_info = QGroupBox("Как это работает")
        vl_info = QVBoxLayout(grp_info)
        info_text = QLabel(
            "1. Игрок берёт первый квест у NPC\n"
            "2. Убивает указанное количество мобов\n"
            "3. Квест автоматически завершается (если включено «Авто-завершение»)\n"
            "4. Следующий квест автоматически стартуется\n"
            "5. И так далее по цепочке...\n\n"
            "Если «Авто-завершение» выключено — игрок должен поговорить с NPC для завершения."
        )
        info_text.setWordWrap(True)
        info_text.setObjectName("labelHint")
        vl_info.addWidget(info_text)
        root.addWidget(grp_info)

        root.addStretch()

    def _add_quest(self):
        r = self.tbl_chain.rowCount()
        base_id = 10600 + r
        self.tbl_chain.insertRow(r)
        self.tbl_chain.setItem(r, 0, QTableWidgetItem(str(base_id)))
        self.tbl_chain.setItem(r, 1, QTableWidgetItem(f"QuestPart{r+1}"))
        self.tbl_chain.setItem(r, 2, QTableWidgetItem("20001"))
        self.tbl_chain.setItem(r, 3, QTableWidgetItem("10"))
        self.tbl_chain.setItem(r, 4, QTableWidgetItem("✓"))
        self.tbl_chain.setItem(r, 5, QTableWidgetItem("10000"))
        self.tbl_chain.setItem(r, 6, QTableWidgetItem("5000"))

    def get_data(self):
        if not self.cb_chain_mode.isChecked():
            return {"enabled": False, "quests": []}
        quests = []
        for r in range(self.tbl_chain.rowCount()):
            auto_finish = tbl_get(self.tbl_chain, r, 4, "").strip().lower() in ("✓", "да", "yes", "1", "true")
            quests.append({
                "quest_id":   int(tbl_get(self.tbl_chain, r, 0) or 0),
                "quest_name": tbl_get(self.tbl_chain, r, 1, f"QuestPart{r+1}"),
                "mob_id":     int(tbl_get(self.tbl_chain, r, 2) or 0),
                "required":   int(tbl_get(self.tbl_chain, r, 3) or 10),
                "auto_finish": auto_finish,
                "adena":      int(tbl_get(self.tbl_chain, r, 5) or 0),
                "exp":        int(tbl_get(self.tbl_chain, r, 6) or 0),
            })
        return {"enabled": True, "quests": quests}


# ═══════════════════════════════════════════════════════════════════════════════
#  TAB 5 — DIALOGUES
# ═══════════════════════════════════════════════════════════════════════════════

class _DialogEntry:
    def __init__(self, title="", npc_name="", file_suffix="01", text="", buttons=None):
        self.title       = title
        self.npc_name    = npc_name
        self.file_suffix = file_suffix
        self.text        = text
        self.buttons     = buttons or []   # list of [label, action]


class DialoguesTab(QWidget):
    def __init__(self):
        super().__init__()
        self._entries = []
        self._current = -1
        self._loading = False
        self._build()

    def _build(self):
        main = QHBoxLayout(self)
        main.setContentsMargins(0, 0, 0, 0)
        main.setSpacing(0)

        # ── Left sidebar ───────────────────────────────────────────────────────
        sidebar = QWidget()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("background-color: #1a1b2e; border-right: 1px solid #2a2b3d;")
        sl = QVBoxLayout(sidebar)
        sl.setContentsMargins(10, 16, 10, 10)
        sl.setSpacing(8)

        sl.addWidget(section_label("  💬 Диалоги"))
        sl.addWidget(hint_label("  Каждый пункт = один .htm файл"))

        self.list_dlg = QListWidget()
        sl.addWidget(self.list_dlg)

        btn_row = QHBoxLayout()
        btn_add_d = QPushButton("＋")
        btn_add_d.setObjectName("btnAdd")
        btn_add_d.setFixedWidth(54)
        btn_rem_d = QPushButton("✕")
        btn_rem_d.setObjectName("btnRemove")
        btn_rem_d.setFixedWidth(54)
        btn_row.addWidget(btn_add_d)
        btn_row.addWidget(btn_rem_d)
        btn_row.addStretch()
        sl.addLayout(btn_row)

        main.addWidget(sidebar)

        # ── Right editor ───────────────────────────────────────────────────────
        right = QWidget()
        rl = QVBoxLayout(right)
        rl.setContentsMargins(20, 16, 20, 10)
        rl.setSpacing(10)

        rl.addWidget(section_label("Редактор диалога"))
        rl.addWidget(separator())

        fl = QFormLayout()
        fl.setSpacing(10)
        fl.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)

        self.edit_dlg_title  = QLineEdit()
        self.edit_dlg_title.setPlaceholderText("Название в списке — напр. 'Принятие квеста'")
        fl.addRow("Название:", self.edit_dlg_title)

        self.edit_dlg_npc = QLineEdit()
        self.edit_dlg_npc.setPlaceholderText("Имя NPC в тексте диалога — напр. 'Капитан Гильберт'")
        fl.addRow("Имя NPC:", self.edit_dlg_npc)

        suffix_row = QHBoxLayout()
        self.edit_dlg_suffix = QLineEdit("01")
        self.edit_dlg_suffix.setMaximumWidth(70)
        suffix_row.addWidget(self.edit_dlg_suffix)
        suffix_row.addWidget(hint_label("← номер файла. Итоговое имя: prefix_qID_01.htm"))
        suffix_row.addStretch()
        fl.addRow("Номер файла:", suffix_row)

        rl.addLayout(fl)

        rl.addWidget(QLabel("Текст NPC:"))
        self.edit_dlg_text = QTextEdit()
        self.edit_dlg_text.setPlaceholderText("Введите текст реплики NPC...\nПеренос строки → <br> в HTML")
        self.edit_dlg_text.setMinimumHeight(100)
        self.edit_dlg_text.setMaximumHeight(150)
        rl.addWidget(self.edit_dlg_text)

        rl.addWidget(QLabel("Кнопки (ссылки в диалоге):"))
        rl.addWidget(hint_label(
            "  Действие: имя .htm файла (следующий диалог) ИЛИ название события (напр. 10600_accept)"
        ))

        btn_btn_row = QHBoxLayout()
        btn_add_b = QPushButton("＋ Кнопку")
        btn_add_b.setObjectName("btnAdd")
        btn_rem_b = QPushButton("✕ Удалить")
        btn_rem_b.setObjectName("btnRemove")
        btn_btn_row.addWidget(btn_add_b)
        btn_btn_row.addWidget(btn_rem_b)
        btn_btn_row.addStretch()
        rl.addLayout(btn_btn_row)

        self.tbl_buttons = make_table(["Текст кнопки", "Действие (файл.htm или событие)"])
        self.tbl_buttons.setMaximumHeight(130)
        rl.addWidget(self.tbl_buttons)

        # Preview
        rl.addWidget(section_label("Предпросмотр HTML"))
        self.edit_preview = QPlainTextEdit()
        self.edit_preview.setReadOnly(True)
        self.edit_preview.setStyleSheet(
            "background-color: #0d0e17; color: #9ece6a;"
            "font-family: Consolas, monospace; font-size: 12px;"
        )
        self.edit_preview.setMaximumHeight(130)
        rl.addWidget(self.edit_preview)

        main.addWidget(right)

        # ── Connections ────────────────────────────────────────────────────────
        btn_add_d.clicked.connect(self._add_dialog)
        btn_rem_d.clicked.connect(self._remove_dialog)
        btn_add_b.clicked.connect(self._add_button)
        btn_rem_b.clicked.connect(lambda: remove_selected_rows(self.tbl_buttons))
        self.list_dlg.currentRowChanged.connect(self._load_dialog)
        self.edit_dlg_title.textChanged.connect(self._save_current)
        self.edit_dlg_npc.textChanged.connect(self._save_and_preview)
        self.edit_dlg_suffix.textChanged.connect(self._save_current)
        self.edit_dlg_text.textChanged.connect(self._save_and_preview)
        self.tbl_buttons.itemChanged.connect(self._save_and_preview)

    # ── Dialog list management ─────────────────────────────────────────────────
    def _add_dialog(self):
        n = self.list_dlg.count() + 1
        e = _DialogEntry(
            title=f"Диалог {n:02d}",
            npc_name="NPC",
            file_suffix=f"{n:02d}",
            text="Текст реплики NPC здесь.",
        )
        self._entries.append(e)
        self.list_dlg.addItem(e.title)
        self.list_dlg.setCurrentRow(len(self._entries) - 1)

    def _remove_dialog(self):
        idx = self.list_dlg.currentRow()
        if 0 <= idx < len(self._entries):
            self._entries.pop(idx)
            self.list_dlg.takeItem(idx)
            self._current = -1

    def _load_dialog(self, idx):
        if not (0 <= idx < len(self._entries)):
            return
        self._loading = True
        e = self._entries[idx]
        self.edit_dlg_title.setText(e.title)
        self.edit_dlg_npc.setText(e.npc_name)
        self.edit_dlg_suffix.setText(e.file_suffix)
        self.edit_dlg_text.setText(e.text)
        self.tbl_buttons.setRowCount(0)
        for label, action in e.buttons:
            r = self.tbl_buttons.rowCount()
            self.tbl_buttons.insertRow(r)
            self.tbl_buttons.setItem(r, 0, QTableWidgetItem(label))
            self.tbl_buttons.setItem(r, 1, QTableWidgetItem(action))
        self._current = idx
        self._loading = False
        self._update_preview()

    def _save_current(self):
        if self._loading: return
        idx = self.list_dlg.currentRow()
        if not (0 <= idx < len(self._entries)): return
        e = self._entries[idx]
        e.title       = self.edit_dlg_title.text()
        e.npc_name    = self.edit_dlg_npc.text()
        e.file_suffix = self.edit_dlg_suffix.text()
        e.text        = self.edit_dlg_text.toPlainText()
        e.buttons = []
        for r in range(self.tbl_buttons.rowCount()):
            e.buttons.append([
                tbl_get(self.tbl_buttons, r, 0, ""),
                tbl_get(self.tbl_buttons, r, 1, ""),
            ])
        item = self.list_dlg.item(idx)
        if item: item.setText(e.title)

    def _save_and_preview(self):
        self._save_current()
        self._update_preview()

    def _update_preview(self):
        npc  = self.edit_dlg_npc.text() or "NPC"
        text = self.edit_dlg_text.toPlainText().replace("\n", "<br>\n")
        lines = ["<html><body>", f"{npc}:<br>", text]
        for r in range(self.tbl_buttons.rowCount()):
            label  = tbl_get(self.tbl_buttons, r, 0, "")
            action = tbl_get(self.tbl_buttons, r, 1, "")
            if label and action:
                lines.append(f'<a action="bypass -h npc?QuestEvent XXXX {action}">{label}</a>')
        lines.append("</body></html>")
        self.edit_preview.setPlainText("\n".join(lines))

    def _add_button(self):
        r = self.tbl_buttons.rowCount()
        self.tbl_buttons.insertRow(r)
        self.tbl_buttons.setItem(r, 0, QTableWidgetItem("Принять квест"))
        self.tbl_buttons.setItem(r, 1, QTableWidgetItem("prefix_q10600_02.htm"))

    def get_data(self):
        self._save_current()
        return [
            {
                "title":       e.title,
                "npc_name":    e.npc_name,
                "file_suffix": e.file_suffix,
                "text":        e.text,
                "buttons":     e.buttons,
            }
            for e in self._entries
        ]


# ═══════════════════════════════════════════════════════════════════════════════
#  TAB 5 — REWARDS
# ═══════════════════════════════════════════════════════════════════════════════

class RewardsTab(QWidget):
    def __init__(self):
        super().__init__()
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(28, 22, 28, 22)
        root.setSpacing(14)

        root.addWidget(section_label("🎁  Настройка наград"))
        root.addWidget(separator())

        # Main rewards
        grp = QGroupBox("Основные награды")
        fl = QFormLayout(grp)
        fl.setSpacing(12)
        fl.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)

        self.spin_adena = QSpinBox()
        self.spin_adena.setRange(0, 2_000_000_000)
        self.spin_adena.setSingleStep(1000)
        self.spin_adena.setSuffix("  Adena")
        fl.addRow("Адена (ID: 57):", self.spin_adena)

        self.spin_exp = QSpinBox()
        self.spin_exp.setRange(0, 2_000_000_000)
        self.spin_exp.setSingleStep(1000)
        fl.addRow("Опыт (EXP):", self.spin_exp)

        self.spin_sp = QSpinBox()
        self.spin_sp.setRange(0, 2_000_000_000)
        self.spin_sp.setSingleStep(100)
        fl.addRow("SP:", self.spin_sp)

        root.addWidget(grp)

        # Additional items
        grp2 = QGroupBox("Дополнительные предметы")
        vl = QVBoxLayout(grp2)
        table_buttons(vl,
            lambda: self._add_item(),
            lambda: remove_selected_rows(self.tbl_items)
        )
        self.tbl_items = make_table(["ID предмета", "Количество", "Комментарий"], stretch_col=2)
        self.tbl_items.setColumnWidth(0, 120)
        self.tbl_items.setColumnWidth(1, 100)
        vl.addWidget(self.tbl_items)
        root.addWidget(grp2)

        # Rate options
        grp3 = QGroupBox("Рейты сервера")
        fl3 = QFormLayout(grp3)
        self.cb_rate_adena = QCheckBox("Применять рейты к Adena (RATE_QUESTS_ADENA_REWARD)")
        self.cb_rate_adena.setChecked(True)
        self.cb_rate_items = QCheckBox("Применять рейты к предметам (RATE_QUESTS_REWARD)")
        fl3.addRow(self.cb_rate_adena)
        fl3.addRow(self.cb_rate_items)
        root.addWidget(grp3)
        root.addStretch()

    def _add_item(self):
        r = self.tbl_items.rowCount()
        self.tbl_items.insertRow(r)
        self.tbl_items.setItem(r, 0, QTableWidgetItem("1234"))
        self.tbl_items.setItem(r, 1, QTableWidgetItem("1"))
        self.tbl_items.setItem(r, 2, QTableWidgetItem("Название предмета"))

    def get_data(self):
        items = []
        for r in range(self.tbl_items.rowCount()):
            items.append({
                "item_id": int(tbl_get(self.tbl_items, r, 0) or 0),
                "count":   int(tbl_get(self.tbl_items, r, 1) or 1),
                "comment": tbl_get(self.tbl_items, r, 2, ""),
            })
        return {
            "adena":        self.spin_adena.value(),
            "exp":          self.spin_exp.value(),
            "sp":           self.spin_sp.value(),
            "rate_adena":   self.cb_rate_adena.isChecked(),
            "rate_items":   self.cb_rate_items.isChecked(),
            "reward_items": items,
        }


# ═══════════════════════════════════════════════════════════════════════════════
#  TAB 6 — EXPORT
# ═══════════════════════════════════════════════════════════════════════════════

class ExportTab(QWidget):
    def __init__(self):
        super().__init__()
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(28, 22, 28, 22)
        root.setSpacing(14)

        root.addWidget(section_label("📤  Генерация файлов"))
        root.addWidget(separator())

        # Folder
        grp = QGroupBox("Папка для сохранения")
        fl = QFormLayout(grp)
        fl.setSpacing(10)
        fl.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)

        row = QHBoxLayout()
        self.edit_folder = QLineEdit()
        self.edit_folder.setPlaceholderText("Путь к папке dist\\gameserver (или любой другой)...")
        self.edit_folder.textChanged.connect(self._update_paths)
        btn_browse = QPushButton("📁  Обзор...")
        btn_browse.setObjectName("btnFolder")
        btn_browse.clicked.connect(self._browse)
        row.addWidget(self.edit_folder)
        row.addWidget(btn_browse)
        fl.addRow("Базовая папка:", row)
        root.addWidget(grp)

        # Languages
        grp2 = QGroupBox("Языки HTML диалогов")
        lang_row = QHBoxLayout(grp2)
        lang_row.setSpacing(16)
        self.cb_ru = QCheckBox("🇷🇺  ru  (Русский)")
        self.cb_en = QCheckBox("🇬🇧  en  (English)")
        self.cb_pl = QCheckBox("🇵🇱  pl  (Polski)")
        self.cb_de = QCheckBox("🇩🇪  de  (Deutsch)")
        self.cb_ru.setChecked(True)
        self.cb_en.setChecked(True)
        for cb in [self.cb_ru, self.cb_en, self.cb_pl, self.cb_de]:
            lang_row.addWidget(cb)
        lang_row.addStretch()
        root.addWidget(grp2)

        # Path preview
        grp3 = QGroupBox("Куда будут сохранены файлы")
        pl = QVBoxLayout(grp3)
        self.lbl_java = QLabel("Java: —")
        self.lbl_html = QLabel("HTML: —")
        for lbl in [self.lbl_java, self.lbl_html]:
            lbl.setObjectName("labelPath")
            lbl.setWordWrap(True)
        pl.addWidget(self.lbl_java)
        pl.addWidget(self.lbl_html)
        root.addWidget(grp3)

        root.addStretch()

        # Generate button
        gen_row = QHBoxLayout()
        gen_row.addStretch()
        self.btn_generate = QPushButton("⚡  СГЕНЕРИРОВАТЬ ФАЙЛЫ")
        self.btn_generate.setObjectName("btnGenerate")
        self.btn_generate.setMinimumHeight(54)
        self.btn_generate.setMinimumWidth(320)
        gen_row.addWidget(self.btn_generate)
        gen_row.addStretch()
        root.addLayout(gen_row)

    def _browse(self):
        folder = QFileDialog.getExistingDirectory(self, "Выберите папку gameserver")
        if folder:
            self.edit_folder.setText(folder.replace("/", "\\"))

    def _update_paths(self, text):
        if text:
            self.lbl_java.setText(f"Java:  {text}\\data\\scripts\\quests\\_XXXX_Name.java")
            self.lbl_html.setText(f"HTML:  {text}\\data\\html\\[ru|en]\\quests\\_XXXX_Name\\prefix_qXXXX_01.htm")
        else:
            self.lbl_java.setText("Java: —")
            self.lbl_html.setText("HTML: —")

    def get_data(self):
        langs = []
        if self.cb_ru.isChecked(): langs.append("ru")
        if self.cb_en.isChecked(): langs.append("en")
        if self.cb_pl.isChecked(): langs.append("pl")
        if self.cb_de.isChecked(): langs.append("de")
        return {
            "base_folder": self.edit_folder.text().strip(),
            "languages":   langs,
        }


# ═══════════════════════════════════════════════════════════════════════════════
#  CODE GENERATOR
# ═══════════════════════════════════════════════════════════════════════════════

class QuestCodeGenerator:

    def generate_chain(self, chain, npc, export):
        """Генерация цепочки квестов"""
        base = export["base_folder"]
        prefix = npc["start_npc_prefix"]
        quests = chain["quests"]
        created, errors = [], []

        java_dir = os.path.join(base, "data", "scripts", "quests")
        try:
            os.makedirs(java_dir, exist_ok=True)
        except Exception as e:
            errors.append(f"Папка Java: {e}")
            return created, errors

        for i, q in enumerate(quests):
            qid = q["quest_id"]
            qname = q["quest_name"]
            prev_qid = quests[i-1]["quest_id"] if i > 0 else None
            next_qid = quests[i+1]["quest_id"] if i < len(quests) - 1 else None

            java_path = os.path.join(java_dir, f"_{qid}_{qname}.java")
            try:
                with open(java_path, "w", encoding="utf-8") as f:
                    f.write(self._gen_chain_quest(q, prev_qid, next_qid, npc, i == 0))
                created.append(java_path)
            except Exception as e:
                errors.append(f"Квест {qid}: {e}")

        return created, errors

    def _gen_chain_quest(self, q, prev_qid, next_qid, npc, is_first):
        """Генерация одного квеста в цепочке"""
        qid = q["quest_id"]
        qname = q["quest_name"]
        mob_id = q["mob_id"]
        required = q["required"]
        auto_finish = q["auto_finish"]
        adena = q["adena"]
        exp = q["exp"]
        prefix = npc["start_npc_prefix"]
        start_npc_id = npc["start_npc_id"]

        imports = [
            "import l2s.gameserver.model.instances.NpcInstance;",
            "import l2s.gameserver.model.quest.QuestState;",
        ]
        if prev_qid:
            imports.append("import l2s.gameserver.model.Player;")

        const_lines = [
            "\t// ── NPC IDs ──────────────────────────────────────",
            f"\tstatic final int START_NPC = {start_npc_id};",
            "\n\t// ── Mob IDs ───────────────────────────────────────",
            f"\tstatic final int MOB = {mob_id};",
        ]

        ctor_lines = [
            f"\t\tsuper(PARTY_NONE, ONETIME);",
        ]
        if is_first:
            ctor_lines.append("\t\taddStartNpc(START_NPC);")
        else:
            ctor_lines.append("\t\taddFirstTalkId(START_NPC);")
            ctor_lines.append("\t\taddTalkId(START_NPC);")
        ctor_lines.append(f"\t\taddKillNpcWithLog(1, \"kills\", {required}, MOB);")

        # onTalk
        on_talk = [
            "\t@Override",
            "\tpublic String onTalk(NpcInstance npc, QuestState st)",
            "\t{",
            "\t\tString htmltext = NO_QUEST_DIALOG;",
            "\t\tint cond = st.getCond();",
            "",
            "\t\tif(npc.getNpcId() == START_NPC)",
            "\t\t{",
        ]

        if is_first:
            on_talk.extend([
                "\t\t\tif(cond == 0)",
                f"\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";",
                "\t\t\telse if(cond == 1)",
                f"\t\t\t\thtmltext = \"{prefix}_q{qid}_03.htm\";",
            ])
        else:
            on_talk.extend([
                "\t\t\tif(cond == 0)",
                "\t\t\t{",
                f"\t\t\t\tif(!st.getPlayer().isQuestCompleted({prev_qid}))",
                f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_00.htm\";  // предыдущий квест не завершён",
                "\t\t\t\telse",
                f"\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";",
                "\t\t\t}",
                "\t\t\telse if(cond == 1)",
                f"\t\t\t\thtmltext = \"{prefix}_q{qid}_03.htm\";",
            ])

        if not auto_finish:
            on_talk.extend([
                "\t\t\telse if(cond == 2)",
                "\t\t\t{",
            ])
            if adena > 0:
                on_talk.append(f"\t\t\t\tst.giveItems(ADENA_ID, {adena}, true, true);")
            if exp > 0:
                on_talk.append(f"\t\t\t\tst.addExpAndSp({exp}, 0);")
            if next_qid:
                on_talk.extend([
                    f"\t\t\t\tst.finishQuest();",
                    f"\t\t\t\tQuestState nextQs = st.getPlayer().getQuestState({next_qid});",
                    "\t\t\t\tif(nextQs == null)",
                    f"\t\t\t\t\tnextQs = QuestHolder.getInstance().getQuest({next_qid}).newQuestState(st.getPlayer());",
                    f"\t\t\t\tnextQs.setCond(1);",
                    f"\t\t\t\thtmltext = \"{prefix}_q{qid}_04.htm\";",
                ])
            else:
                on_talk.extend([
                    "\t\t\t\tst.finishQuest();",
                    f"\t\t\t\thtmltext = \"{prefix}_q{qid}_04.htm\";",
                ])
            on_talk.append("\t\t\t}")

        on_talk.extend([
            "\t\t}",
            "\t\treturn htmltext;",
            "\t}",
        ])

        # onFirstTalk (для не-первых квестов)
        on_first_talk = []
        if not is_first:
            on_first_talk = [
                "\t@Override",
                "\tpublic String onFirstTalk(NpcInstance npc, Player player)",
                "\t{",
                f"\t\tif(player.isQuestCompleted({prev_qid}) && player.getQuestState(this) == null)",
                "\t\t{",
                "\t\t\tQuestState st = newQuestState(player);",
                "\t\t\tst.setCond(1);",
                "\t\t}",
                "\t\treturn \"\";",
                "\t}",
            ]

        # onEvent
        on_event = [
            "\t@Override",
            "\tpublic String onEvent(String event, QuestState st, NpcInstance npc)",
            "\t{",
        ]
        if is_first:
            on_event.extend([
                f"\t\tif(event.equalsIgnoreCase(\"{prefix}_q{qid}_02.htm\"))",
                "\t\t\tst.setCond(1);",
            ])
        on_event.append("\t\treturn event;")
        on_event.append("\t}")

        # onKill
        on_kill = [
            "\t@Override",
            "\tpublic String onKill(NpcInstance npc, QuestState st)",
            "\t{",
            "\t\tif(st.getCond() == 1 && npc.getNpcId() == MOB)",
            "\t\t{",
            "\t\t\tif(updateKill(npc, st))",
            "\t\t\t{",
        ]
        if auto_finish:
            on_kill.append("\t\t\t\tst.setCond(2);")
            if adena > 0:
                on_kill.append(f"\t\t\t\tst.giveItems(ADENA_ID, {adena}, true, true);")
            if exp > 0:
                on_kill.append(f"\t\t\t\tst.addExpAndSp({exp}, 0);")
            if next_qid:
                on_kill.extend([
                    f"\t\t\t\tst.finishQuest();",
                    f"\t\t\t\tQuestState nextQs = st.getPlayer().getQuestState({next_qid});",
                    "\t\t\t\tif(nextQs == null)",
                    f"\t\t\t\t\tnextQs = QuestHolder.getInstance().getQuest({next_qid}).newQuestState(st.getPlayer());",
                    f"\t\t\t\tnextQs.setCond(1);",
                ])
            else:
                on_kill.append("\t\t\t\tst.finishQuest();")
        else:
            on_kill.append("\t\t\t\tst.setCond(2);")
        on_kill.extend([
            "\t\t\t}",
            "\t\t}",
            "\t\treturn null;",
            "\t}",
        ])

        # Assemble
        lines = [
            "package quests;",
            "",
            *imports,
            "",
            "import l2s.gameserver.data.QuestHolder;",
            "",
            f"public class _{qid}_{qname} extends QuestScript",
            "{",
            *const_lines,
            "",
            f"\tpublic _{qid}_{qname}()",
            "\t{",
            *ctor_lines,
            "\t}",
            "",
        ]
        if on_first_talk:
            lines.extend([*on_first_talk, ""])
        lines.extend([
            *on_talk,
            "",
            *on_event,
            "",
            *on_kill,
            "}",
        ])
        return "\n".join(lines)

    def generate_all(self, general, npc, tasks, dialogs, rewards, export):
        base       = export["base_folder"]
        quest_id   = general["quest_id"]
        quest_name = general["quest_name"]
        prefix     = npc["start_npc_prefix"]

        created, errors = [], []

        # ── Java ──────────────────────────────────────────────────────────────
        java_dir  = os.path.join(base, "data", "scripts", "quests")
        java_path = os.path.join(java_dir, f"_{quest_id}_{quest_name}.java")
        try:
            os.makedirs(java_dir, exist_ok=True)
            with open(java_path, "w", encoding="utf-8") as f:
                f.write(self._gen_java(general, npc, tasks, rewards))
            created.append(java_path)
        except Exception as e:
            errors.append(f"Java файл: {e}")

        # ── HTML ─────────────────────────────────────────────────────────────
        folder_name = f"_{quest_id}_{quest_name}"
        for lang in export["languages"]:
            html_dir = os.path.join(base, "data", "html", lang, "quests", folder_name)
            try:
                os.makedirs(html_dir, exist_ok=True)
            except Exception as e:
                errors.append(f"Папка HTML ({lang}): {e}")
                continue
            for dlg in dialogs:
                fname = f"{prefix}_q{quest_id}_{dlg['file_suffix']}.htm"
                fpath = os.path.join(html_dir, fname)
                try:
                    with open(fpath, "w", encoding="utf-8") as f:
                        f.write(self._gen_html(dlg, quest_id))
                    if lang == export["languages"][0]:   # count once
                        created.append(fpath)
                except Exception as e:
                    errors.append(f"HTML {fname} ({lang}): {e}")

        return created, errors

    # ── Java generation ───────────────────────────────────────────────────────
    def _gen_java(self, general, npc, tasks, rewards):
        qid    = general["quest_id"]
        qname  = general["quest_name"]
        party  = general["party_type"]
        repeat = general["repeat_type"]
        minlvl = general["min_level"]
        prefix = npc["start_npc_prefix"]
        start_id = npc["start_npc_id"]
        qt     = tasks["quest_type"]

        imports = set([
            "import l2s.gameserver.model.instances.NpcInstance;",
            "import l2s.gameserver.model.quest.QuestState;",
        ])
        if not general["all_races"] and general["races"]:
            imports.add("import l2s.gameserver.model.base.Race;")

        # ── Constants ─────────────────────────────────────────────────────────
        const_lines = ["\t// ── NPC IDs ──────────────────────────────────────"]
        const_lines.append(f"\tstatic final int START_NPC = {start_id};")
        for i, tn in enumerate(npc["talk_npcs"], 1):
            const_lines.append(f"\tstatic final int TALK_NPC_{i} = {tn['id']};  // {tn['name']}")

        ctor_lines = [f"\t\tsuper({party}, {repeat});", "\t\taddStartNpc(START_NPC);"]
        for i in range(len(npc["talk_npcs"])):
            ctor_lines.append(f"\t\taddTalkId(TALK_NPC_{i+1});")

        # ── Type-specific ──────────────────────────────────────────────────────
        on_talk_cond0, on_talk_cond1, on_event_lines, on_kill_lines = [], [], [], []
        need_kill = False

        rate_adena = "true" if rewards["rate_adena"] else "false"
        rate_items = "true" if rewards["rate_items"] else "false"

        def reward_lines(indent="\t\t\t\t"):
            lines = []
            if rewards["adena"] > 0:
                lines.append(f"{indent}st.giveItems(ADENA_ID, {rewards['adena']}, {rate_adena}, true);")
            for item in rewards["reward_items"]:
                lines.append(f"{indent}st.giveItems({item['item_id']}, {item['count']}, {rate_items}, false);  // {item['comment']}")
            if rewards["exp"] > 0 or rewards["sp"] > 0:
                lines.append(f"{indent}st.addExpAndSp({rewards['exp']}, {rewards['sp']});")
            lines.append(f"{indent}st.finishQuest();")
            return lines

        if qt == "KILL_DROP":
            mobs = tasks["mobs_drop"]
            if mobs:
                const_lines.append("\n\t// ── Quest Items ──────────────────────────────────")
                for i, m in enumerate(mobs, 1):
                    const_lines.append(f"\tstatic final int QUEST_ITEM_{i} = {m['item_id']};  // {m['comment']}")
                const_lines.append("\n\t// ── Mob IDs ───────────────────────────────────────")
                for i, m in enumerate(mobs, 1):
                    const_lines.append(f"\tstatic final int MOB_{i} = {m['mob_id']};  // {m['comment']}")
                mob_ids = ", ".join(f"MOB_{i}" for i in range(1, len(mobs)+1))
                item_ids = ", ".join(f"QUEST_ITEM_{i}" for i in range(1, len(mobs)+1))
                ctor_lines.append(f"\t\taddKillId({mob_ids});")
                ctor_lines.append(f"\t\taddQuestItem({item_ids});")
                need_kill = True

                # cond == 0
                if minlvl > 1:
                    on_talk_cond0.append(f"\t\t\t\tif(st.getPlayer().getLevel() < {minlvl})")
                    on_talk_cond0.append(f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_00.htm\";")
                    on_talk_cond0.append(f"\t\t\t\telse")
                    on_talk_cond0.append(f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";")
                else:
                    on_talk_cond0.append(f"\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";")

                # cond == 1
                check = " && ".join(
                    f"st.getQuestItemsCount(QUEST_ITEM_{i}) >= {m['required']}"
                    for i, m in enumerate(mobs, 1)
                )
                on_talk_cond1.extend([
                    "\t\t\telse if(cond == 1)",
                    "\t\t\t{",
                    f"\t\t\t\tif({check})",
                    "\t\t\t\t{",
                ])
                for i in range(1, len(mobs)+1):
                    on_talk_cond1.append(f"\t\t\t\t\tst.takeItems(QUEST_ITEM_{i}, -1);")
                on_talk_cond1.extend(reward_lines())
                on_talk_cond1.extend([
                    f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_04.htm\";",
                    "\t\t\t\t}",
                    "\t\t\t\telse",
                    f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_03.htm\";",
                    "\t\t\t}",
                ])

                on_event_lines.extend([
                    f"\t\tif(event.equalsIgnoreCase(\"{prefix}_q{qid}_02.htm\"))",
                    "\t\t\tst.setCond(1);",
                ])

                on_kill_lines.append("\t\tif(st.getCond() == 1)")
                on_kill_lines.append("\t\t{")
                for i, m in enumerate(mobs, 1):
                    on_kill_lines.extend([
                        f"\t\t\tif(npc.getNpcId() == MOB_{i})",
                        f"\t\t\t\tif(st.rollAndGive(QUEST_ITEM_{i}, {m['count']}, {m['count']}, {m['required']}, {m['chance']}))",
                        "\t\t\t\t\tst.playSound(SOUND_MIDDLE);",
                    ])
                on_kill_lines.append("\t\t}")

        elif qt == "KILL_COUNT":
            mobs = tasks["mobs_count"]
            kill_var = tasks["kill_var"]
            if mobs:
                const_lines.append("\n\t// ── Mob IDs ───────────────────────────────────────")
                for i, m in enumerate(mobs, 1):
                    const_lines.append(f"\tstatic final int MOB_{i} = {m['mob_id']};  // {m['comment']}")
                mob_ids  = ", ".join(f"MOB_{i}" for i in range(1, len(mobs)+1))
                max_kills = mobs[0]["required"]
                ctor_lines.append(f"\t\taddKillNpcWithLog(1, \"{kill_var}\", {max_kills}, {mob_ids});")
                need_kill = True

                if minlvl > 1:
                    on_talk_cond0.append(f"\t\t\t\tif(st.getPlayer().getLevel() < {minlvl})")
                    on_talk_cond0.append(f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_00.htm\";")
                    on_talk_cond0.append(f"\t\t\t\telse")
                    on_talk_cond0.append(f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";")
                else:
                    on_talk_cond0.append(f"\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";")

                on_talk_cond1.extend([
                    "\t\t\telse if(cond == 1)",
                    f"\t\t\t\thtmltext = \"{prefix}_q{qid}_03.htm\";",
                    "\t\t\telse if(cond == 2)",
                    "\t\t\t{",
                ])
                on_talk_cond1.extend(reward_lines("\t\t\t\t"))
                on_talk_cond1.extend([
                    f"\t\t\t\thtmltext = \"{prefix}_q{qid}_04.htm\";",
                    "\t\t\t}",
                ])

                on_event_lines.extend([
                    f"\t\tif(event.equalsIgnoreCase(\"{prefix}_q{qid}_02.htm\"))",
                    "\t\t\tst.setCond(1);",
                ])
                on_kill_lines.extend([
                    "\t\tif(st.getCond() == 1)",
                    "\t\t\tif(updateKill(npc, st))",
                    "\t\t\t\tst.setCond(2);",
                ])

        elif qt == "COLLECT":
            items = tasks["collect_items"]
            if items:
                const_lines.append("\n\t// ── Item IDs to collect ──────────────────────────")
                for i, it in enumerate(items, 1):
                    const_lines.append(f"\tstatic final int ITEM_{i} = {it['item_id']};  // {it['comment']}")

                if minlvl > 1:
                    on_talk_cond0.append(f"\t\t\t\tif(st.getPlayer().getLevel() < {minlvl})")
                    on_talk_cond0.append(f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_00.htm\";")
                    on_talk_cond0.append(f"\t\t\t\telse")
                    on_talk_cond0.append(f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";")
                else:
                    on_talk_cond0.append(f"\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";")

                check = " && ".join(
                    f"st.getQuestItemsCount(ITEM_{i}) >= {it['required']}"
                    for i, it in enumerate(items, 1)
                )
                on_talk_cond1.extend([
                    "\t\t\telse if(cond == 1)",
                    "\t\t\t{",
                    f"\t\t\t\tif({check})",
                    "\t\t\t\t{",
                ])
                for i in range(1, len(items)+1):
                    on_talk_cond1.append(f"\t\t\t\t\tst.takeItems(ITEM_{i}, -1);")
                on_talk_cond1.extend(reward_lines())
                on_talk_cond1.extend([
                    f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_04.htm\";",
                    "\t\t\t\t}",
                    "\t\t\t\telse",
                    f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_03.htm\";",
                    "\t\t\t}",
                ])
                on_event_lines.extend([
                    f"\t\tif(event.equalsIgnoreCase(\"{prefix}_q{qid}_02.htm\"))",
                    "\t\t\tst.setCond(1);",
                ])
        else:  # TALK
            if minlvl > 1:
                on_talk_cond0.append(f"\t\t\t\tif(st.getPlayer().getLevel() < {minlvl})")
                on_talk_cond0.append(f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_00.htm\";")
                on_talk_cond0.append(f"\t\t\t\telse")
                on_talk_cond0.append(f"\t\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";")
            else:
                on_talk_cond0.append(f"\t\t\t\thtmltext = \"{prefix}_q{qid}_01.htm\";")
            on_event_lines.extend([
                f"\t\tif(event.equalsIgnoreCase(\"{prefix}_q{qid}_02.htm\"))",
                "\t\t\tst.setCond(1);",
            ])
            on_talk_cond1.extend(reward_lines("\t\t\t"))
            on_talk_cond1.extend([
                f"\t\t\thtmltext = \"{prefix}_q{qid}_03.htm\";",
            ])

        # ── onTalk method ──────────────────────────────────────────────────────
        on_talk = [
            "\t@Override",
            "\tpublic String onTalk(NpcInstance npc, QuestState st)",
            "\t{",
            "\t\tString htmltext = NO_QUEST_DIALOG;",
            "\t\tint cond = st.getCond();",
            "",
            "\t\tif(npc.getNpcId() == START_NPC)",
            "\t\t{",
            "\t\t\tif(cond == 0)",
            "\t\t\t{",
            *on_talk_cond0,
            "\t\t\t}",
            *on_talk_cond1,
            "\t\t}",
        ]
        for i, tn in enumerate(npc["talk_npcs"], 1):
            on_talk.extend([
                f"\t\telse if(npc.getNpcId() == TALK_NPC_{i})",
                "\t\t{",
                "\t\t\tif(cond == 1)",
                f"\t\t\t\thtmltext = \"{tn['prefix']}_q{qid}_01.htm\";",
                "\t\t}",
            ])
        on_talk.extend(["\t\treturn htmltext;", "\t}"])

        # ── onEvent method ─────────────────────────────────────────────────────
        on_event = [
            "\t@Override",
            "\tpublic String onEvent(String event, QuestState st, NpcInstance npc)",
            "\t{",
            *(on_event_lines or ["\t\t// TODO: обработка событий"]),
            "\t\treturn event;",
            "\t}",
        ]

        # ── onKill method ──────────────────────────────────────────────────────
        on_kill = []
        if need_kill and on_kill_lines:
            on_kill = [
                "\t@Override",
                "\tpublic String onKill(NpcInstance npc, QuestState st)",
                "\t{",
                *on_kill_lines,
                "\t\treturn null;",
                "\t}",
            ]

        # ── Race check comment ─────────────────────────────────────────────────
        race_comment = []
        if not general["all_races"] and general["races"]:
            race_names = " | ".join(general["races"])
            race_comment = [f"\t// TODO: ограничение расы — добавьте проверку в onTalk: {race_names}"]

        # ── Assemble file ──────────────────────────────────────────────────────
        lines = [
            "package quests;",
            "",
            *sorted(imports),
            "",
            f"public class _{qid}_{qname} extends QuestScript",
            "{",
            *const_lines,
            *race_comment,
            "",
            f"\tpublic _{qid}_{qname}()",
            "\t{",
            *ctor_lines,
            "\t}",
            "",
            *on_talk,
            "",
            *on_event,
        ]
        if on_kill:
            lines.extend(["", *on_kill])
        lines.append("}")
        return "\n".join(lines)

    # ── HTML generation ───────────────────────────────────────────────────────
    def _gen_html(self, dlg, quest_id):
        npc_name = dlg["npc_name"] or "NPC"
        text = dlg["text"].replace("\n", "<br>\n")
        lines = [
            "<html><body>",
            f"{npc_name}:<br>",
            text,
        ]
        for label, action in dlg.get("buttons", []):
            if label and action:
                lines.append(
                    f'<a action="bypass -h npc?QuestEvent {quest_id} {action}">{label}</a>'
                )
        lines.append("</body></html>")
        return "\n".join(lines)


# ═══════════════════════════════════════════════════════════════════════════════
#  MAIN WINDOW
# ═══════════════════════════════════════════════════════════════════════════════

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_TITLE)
        self.setMinimumSize(1020, 740)
        self.resize(1120, 780)
        self.generator = QuestCodeGenerator()
        self._build()

    def _build(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ── Header ────────────────────────────────────────────────────────────
        header = QWidget()
        header.setFixedHeight(58)
        header.setStyleSheet("background-color: #1e2030; border-bottom: 1px solid #2a2b3d;")
        hl = QHBoxLayout(header)
        hl.setContentsMargins(20, 0, 20, 0)

        ico   = QLabel("⚔")
        ico.setStyleSheet("font-size: 26px; color: #7aa2f7; margin-right: 4px;")
        title = QLabel(APP_TITLE)
        title.setStyleSheet("font-size: 16px; font-weight: bold; color: #c0caf5;")
        sub   = QLabel("  Генератор квестов для L2Script сервера")
        sub.setStyleSheet("font-size: 11px; color: #565f89;")

        hl.addWidget(ico)
        hl.addWidget(title)
        hl.addWidget(sub)
        hl.addStretch()
        layout.addWidget(header)

        # ── Tabs ──────────────────────────────────────────────────────────────
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)

        self.tab_general  = GeneralTab()
        self.tab_npc      = NpcTab()
        self.tab_tasks    = TasksTab()
        self.tab_chain    = ChainTab()
        self.tab_dialogs  = DialoguesTab()
        self.tab_rewards  = RewardsTab()
        self.tab_export   = ExportTab()

        self.tabs.addTab(scrollable(self.tab_general),  "⚙   Основное")
        self.tabs.addTab(scrollable(self.tab_npc),      "👤  NPC")
        self.tabs.addTab(scrollable(self.tab_tasks),    "⚔   Задание")
        self.tabs.addTab(scrollable(self.tab_chain),    "🔗  Цепочка")
        self.tabs.addTab(self.tab_dialogs,              "💬  Диалоги")
        self.tabs.addTab(scrollable(self.tab_rewards),  "🎁  Награды")
        self.tabs.addTab(scrollable(self.tab_export),   "📤  Генерация")

        layout.addWidget(self.tabs)

        # ── Status bar ────────────────────────────────────────────────────────
        self.statusBar().showMessage(
            "Готов к работе. Заполните настройки квеста и перейдите на вкладку «Генерация»."
        )

        self.tab_export.btn_generate.clicked.connect(self._generate)

    def _generate(self):
        general = self.tab_general.get_data()
        npc     = self.tab_npc.get_data()
        tasks   = self.tab_tasks.get_data()
        chain   = self.tab_chain.get_data()
        dialogs = self.tab_dialogs.get_data()
        rewards = self.tab_rewards.get_data()
        export  = self.tab_export.get_data()

        # Validation
        if chain["enabled"] and chain["quests"]:
            if not chain["quests"]:
                QMessageBox.warning(self, "Ошибка", "Добавьте хотя бы один квест в цепочку.")
                self.tabs.setCurrentIndex(3)
                return
            for q in chain["quests"]:
                if not q["quest_name"] or not re.match(r'^[A-Za-z][A-Za-z0-9]*$', q["quest_name"]):
                    QMessageBox.warning(self, "Ошибка", f"Название квеста '{q['quest_name']}' должно содержать только латинские буквы и цифры,\nбез пробелов и начинаться с буквы.")
                    self.tabs.setCurrentIndex(3)
                    return
        elif not general["quest_name"] or not re.match(r'^[A-Za-z][A-Za-z0-9]*$', general["quest_name"]):
            QMessageBox.warning(self, "Ошибка", "Название квеста должно содержать только латинские буквы и цифры,\nбез пробелов и начинаться с буквы.")
            self.tabs.setCurrentIndex(0)
            return

        if not export["base_folder"] or not os.path.isdir(export["base_folder"]):
            QMessageBox.warning(self, "Ошибка", "Выберите существующую базовую папку для сохранения файлов.")
            self.tabs.setCurrentIndex(5)
            return

        if not export["languages"]:
            QMessageBox.warning(self, "Ошибка", "Выберите хотя бы один язык для HTML файлов.")
            self.tabs.setCurrentIndex(5)
            return

        try:
            if chain["enabled"] and chain["quests"]:
                created, errors = self.generator.generate_chain(chain, npc, export)
            else:
                created, errors = self.generator.generate_all(general, npc, tasks, dialogs, rewards, export)

            lines = [f"✅ Успешно создано файлов: {len(created)}", ""]
            for p in created:
                lines.append(f"  • {os.path.basename(p)}")

            if errors:
                lines.extend(["", f"⚠️  Ошибок: {len(errors)}"])
                for e in errors:
                    lines.append(f"  • {e}")

            box = QMessageBox(self)
            box.setWindowTitle("Готово!")
            box.setText("\n".join(lines))
            box.setIcon(QMessageBox.Information if not errors else QMessageBox.Warning)
            box.exec_()

            if chain["enabled"] and chain["quests"]:
                self.statusBar().showMessage(
                    f"✅  Сгенерирована цепочка из {len(chain['quests'])} квестов  •  {len(created)} файлов  •  {export['base_folder']}"
                )
            else:
                qname = general["quest_name"]
                qid   = general["quest_id"]
                self.statusBar().showMessage(
                    f"✅  Сгенерирован квест _{qid}_{qname}  •  {len(created)} файлов  •  {export['base_folder']}"
                )
        except Exception as e:
            QMessageBox.critical(self, "Критическая ошибка", f"Ошибка при генерации:\n\n{e}")


# ═══════════════════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(DARK_STYLE)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

