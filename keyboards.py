from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from database import get_all_fighters
import logging

logger = logging.getLogger(__name__)

# ---------------- Головна клавіатура ----------------
def main_keyboard_inline() -> InlineKeyboardMarkup:
    """
    Головна клавіатура бота.
    Містить кнопки: Додати, Видалити, Список, Почати бій, Інформація
    """
    logger.info("Створення головної клавіатури")
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Додати бійця", callback_data="add_fighter")],
        [InlineKeyboardButton(text="Видалити бійця", callback_data="delete_fighter")],
        [InlineKeyboardButton(text="Список бійців", callback_data="list_fighters")],
        [InlineKeyboardButton(text="Почати бій", callback_data="start_fight")],
        [InlineKeyboardButton(text="Інформація", callback_data="info")]
    ])

# ---------------- Клавіатура Скасування ----------------
def cancel_keyboard_inline() -> InlineKeyboardMarkup:
    """
    Клавіатура з однією кнопкою скасування.
    """
    logger.info("Створення клавіатури скасування")
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Скасувати", callback_data="cancel")]
    ])

# ---------------- Клавіатура списку бійців ----------------
def build_fighters_keyboard() -> InlineKeyboardMarkup:
    """
    Створює клавіатуру з бійцями з бази.
    """
    fighters = get_all_fighters()
    logger.info(f"Створення клавіатури з {len(fighters)} бійцями")
    
    buttons = []
    for f in fighters:
        name = f.get("name", str(f))
        buttons.append([InlineKeyboardButton(text=name, callback_data=name)])
    
    logger.debug(f"Створено {len(buttons)} кнопок для бійців")
    return InlineKeyboardMarkup(inline_keyboard=buttons)

# ---------------- Клавіатура вибору стилю бою ----------------
def styles_keyboard() -> InlineKeyboardMarkup:
    """
    Меню вибору стилю бою.
    """
    logger.info("Створення меню вибору стилю")
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🥋 Карате", callback_data="karate")],
        [InlineKeyboardButton(text="🥊 Бокс", callback_data="boxing")],
        [InlineKeyboardButton(text="💥 MMA", callback_data="mma")],
        [InlineKeyboardButton(text="🦵 Кікбоксинг", callback_data="kickboxing")],
        [InlineKeyboardButton(text="⬅ Назад", callback_data="info")]
    ])

# ---------------- Клавіатури бійців для кожного стилю ----------------
def karate_fighters_keyboard() -> InlineKeyboardMarkup:
    logger.info("Створення клавіатури бійців карате")
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Lyoto Machida", callback_data="machida")],
        [InlineKeyboardButton(text="Stephen Thompson", callback_data="thompson")],
        [InlineKeyboardButton(text="Georges St-Pierre", callback_data="gsp")],
        [InlineKeyboardButton(text="⬅ Назад", callback_data="info")]
    ])

def boxing_fighters_keyboard() -> InlineKeyboardMarkup:
    logger.info("Створення клавіатури боксерів")
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Mike Tyson", callback_data="tyson")],
        [InlineKeyboardButton(text="Muhammad Ali", callback_data="ali")],
        [InlineKeyboardButton(text="Floyd Mayweather", callback_data="mayweather")],
        [InlineKeyboardButton(text="⬅ Назад", callback_data="info")]
    ])

def mma_fighters_keyboard() -> InlineKeyboardMarkup:
    logger.info("Створення клавіатури бійців MMA")
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Conor McGregor", callback_data="mcgregor")],
        [InlineKeyboardButton(text="Khabib Nurmagomedov", callback_data="khabib")],
        [InlineKeyboardButton(text="Jon Jones", callback_data="jones")],
        [InlineKeyboardButton(text="⬅ Назад", callback_data="info")]
    ])

def kickboxing_fighters_keyboard() -> InlineKeyboardMarkup:
    logger.info("Створення клавіатури бійців кікбоксингу")
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Giorgio Petrosyan", callback_data="petrosyan")],
        [InlineKeyboardButton(text="Rico Verhoeven", callback_data="verhoeven")],
        [InlineKeyboardButton(text="Badr Hari", callback_data="hari")],
        [InlineKeyboardButton(text="⬅ Назад", callback_data="info")]
    ])