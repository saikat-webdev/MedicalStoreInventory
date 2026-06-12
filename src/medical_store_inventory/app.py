import os
import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
from .db import add_stock, get_current_inventory, get_expiring_items
from .ocr import extract_medicine_info_from_bytes

class MedicalStoreInventoryApp(toga.App):
    def startup(self):
        self.main_window = toga.MainWindow(title=self.formal_name)
        self._build_interface()
        self.main_window.show()
        self._refresh_inventory()

    def _build_interface(self):
        self.title_label = toga.Label(
            "Medical Store Inventory",
            style=Pack(font_size=24, padding_bottom=10),
        )

        self.status_label = toga.Label("Ready", style=Pack(padding_bottom=10))

        self.name_input = toga.TextInput(placeholder="Medicine name", style=Pack(flex=1))
        self.batch_input = toga.TextInput(placeholder="Batch number", style=Pack(flex=1))
        self.expiry_input = toga.TextInput(placeholder="Expiry date (YYYY-MM-DD)", style=Pack(flex=1))
        self.quantity_input = toga.NumberInput(value=1, style=Pack(width=80))

        self.scan_button = toga.Button("Scan package image", on_press=self.scan_package_image)
        self.add_button = toga.Button("Add / Update stock", on_press=self.add_stock_item)
        self.refresh_button = toga.Button("Refresh inventory", on_press=lambda w: self._refresh_inventory())

        form_box = toga.Box(
            children=[
                toga.Box(children=[self.name_input, self.batch_input], style=Pack(direction=ROW, gap=10)),
                toga.Box(children=[self.expiry_input, self.quantity_input], style=Pack(direction=ROW, gap=10, padding_top=10)),
                toga.Box(children=[self.scan_button, self.add_button, self.refresh_button], style=Pack(direction=ROW, gap=10, padding_top=10)),
            ],
            style=Pack(direction=COLUMN, padding_bottom=20),
        )

        self.inventory_table = toga.Table(
            headings=["ID", "Medicine", "Batch", "Expiry", "Qty"],
            data=[],
            style=Pack(flex=1),
        )

        self.alert_box = toga.Box(style=Pack(direction=COLUMN, padding_top=10))

        self.main_window.content = toga.Box(
            children=[
                self.title_label,
                self.status_label,
                form_box,
                self.inventory_table,
                self.alert_box,
            ],
            style=Pack(direction=COLUMN, padding=15, flex=1),
        )

    def scan_package_image(self, widget):
        result = self.main_window.open_file_dialog(
            title="Select package image",
            file_types=[("Image files", ["png", "jpg", "jpeg", "bmp", "tiff"])],
        )
        if not result:
            return

        try:
            with open(result, "rb") as f:
                image_bytes = f.read()
            parsed = extract_medicine_info_from_bytes(image_bytes)
            self.name_input.value = parsed.get("medicine_name", "")
            self.batch_input.value = parsed.get("batch_number", "")
            self.expiry_input.value = parsed.get("expiry_date", "")
            self.status_label.text = "OCR scan complete. Verify the extracted values before saving."
        except Exception as exc:
            self.status_label.text = f"Failed to scan image: {exc}"

    def add_stock_item(self, widget):
        try:
            added_item = add_stock(
                medicine_name=self.name_input.value,
                batch_number=self.batch_input.value,
                expiry_date=self.expiry_input.value,
                quantity=int(self.quantity_input.value),
            )
            self.status_label.text = f"Saved {added_item.medicine_name} (batch {added_item.batch_number})."
            self._refresh_inventory()
        except Exception as exc:
            self.status_label.text = f"Error: {exc}"

    def _refresh_inventory(self):
        inventory = get_current_inventory()
        self.inventory_table.data = [
            [item["id"], item["medicine_name"], item["batch_number"], item["expiry_date"], item["quantity"]]
            for item in inventory
        ]
        expiring = get_expiring_items(days=30)
        self.alert_box.children.clear()
        if expiring:
            self.alert_box.add(toga.Label("Items expiring within 30 days:", style=Pack(font_weight="bold", padding_bottom=5)))
            for item in expiring:
                self.alert_box.add(
                    toga.Label(
                        f"{item['medicine_name']} (batch {item['batch_number']}) expires {item['expiry_date']}"
                    )
                )
        else:
            self.alert_box.add(toga.Label("No items are nearing expiration in the next 30 days."))


def main():
    return MedicalStoreInventoryApp("Medical Store Inventory", "com.example.medicalstore")
