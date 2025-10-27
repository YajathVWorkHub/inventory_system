import json
import logging
from datetime import datetime
from typing import Dict, List, Optional

# Configure logging
logging.basicConfig(
    filename="inventory.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Global variable
stock_data: Dict[str, int] = {}


def addItem(item: str, qty: int = 0, logs: Optional[List[str]] = None) -> None:
    """Add a given quantity of an item to the inventory."""
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning("Invalid input types for addItem: item=%s, qty=%s", item, qty)
        return

    if qty <= 0:
        logging.warning("Attempted to add non-positive quantity: %d", qty)
        return

    global stock_data
    stock_data[item] = stock_data.get(item, 0) + qty

    if logs is None:
        logs = []
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    logging.info("Added %d of %s", qty, item)


def removeItem(item: str, qty: int) -> None:
    """Remove a given quantity of an item from the inventory."""
    try:
        if item not in stock_data:
            logging.warning("Attempted to remove non-existent item: %s", item)
            return
        if qty <= 0:
            logging.warning("Invalid quantity for removal: %d", qty)
            return

        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
            logging.info("Item %s removed from stock (quantity depleted).", item)
        else:
            logging.info("Removed %d of %s", qty, item)
    except KeyError as e:
        logging.error("Error removing item: %s", e)


def getQty(item: str) -> int:
    """Return the quantity of a given item."""
    return stock_data.get(item, 0)


def loadData(file: str = "inventory.json") -> None:
    """Load inventory data from a JSON file."""
    global stock_data
    try:
        with open(file, "r", encoding="utf-8") as f:
            stock_data = json.load(f)
        logging.info("Data loaded successfully from %s", file)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        logging.error("Error loading data: %s", e)
        stock_data = {}


def saveData(file: str = "inventory.json") -> None:
    """Save inventory data to a JSON file."""
    try:
        with open(file, "w", encoding="utf-8") as f:
            json.dump(stock_data, f, indent=4)
        logging.info("Data saved successfully to %s", file)
    except OSError as e:
        logging.error("Error saving data: %s", e)


def printData() -> None:
    """Print current inventory data."""
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def checkLowItems(threshold: int = 5) -> list[str]:
    """Return a list of items below the threshold quantity."""
    return [item for item, qty in stock_data.items() if qty < threshold]


def main() -> None:
    """Main function for demonstration."""
    addItem("apple", 10)
    addItem("banana", 2)
    removeItem("apple", 3)
    removeItem("orange", 1)
    print("Apple stock:", getQty("apple"))
    print("Low items:", checkLowItems())
    saveData()
    loadData()
    printData()


if __name__ == "__main__":
    main()
