import json
import os
import logging
from models import Fighter
from decorators import sync_log_function_call

logger = logging.getLogger(__name__)
FILE_NAME = "data.json"

@sync_log_function_call
def load_data():
    """Завантаження даних з файлу"""
    if not os.path.exists(FILE_NAME):
        logger.info(f"Файл {FILE_NAME} не існує, створюємо порожній список")
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)
            logger.info(f"Завантажено {len(data)} записів з {FILE_NAME}")
            return data
    except json.JSONDecodeError:
        logger.warning(f"Файл {FILE_NAME} пошкоджено, повертаю порожній список")
        return []
    except Exception as e:
        logger.error(f"Помилка при завантаженні даних: {e}")
        return []

@sync_log_function_call
def save_data(data):
    """Збереження даних у файл"""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        logger.info(f"Збережено {len(data)} записів у {FILE_NAME}")
    except Exception as e:
        logger.error(f"Помилка при збереженні даних: {e}")
        raise

@sync_log_function_call
def add_fighter(fighter_data):
    """
    Додавання бійця до бази даних.
    Приймає або об'єкт Fighter, або словник з даними бійця.
    """
    # Якщо передано об'єкт Fighter, використовуємо його
    if isinstance(fighter_data, Fighter):
        fighter = fighter_data.dict()
        logger.info(f"Отримано об'єкт Fighter: {fighter_data.name}")
    else:
        # Якщо передано словник, валідуємо через Pydantic
        try:
            validated_fighter = Fighter(**fighter_data)
            fighter = validated_fighter.dict()
            logger.info(f"Валідовано дані бійця: {fighter_data.get('name', 'невідомо')}")
        except Exception as e:
            logger.error(f"Помилка валідації даних бійця: {e}")
            raise ValueError(f"Невірні дані бійця: {e}")
    
    data = load_data()
    data.append(fighter)
    save_data(data)
    logger.info(f"Бійця {fighter['name']} додано до бази")
    return fighter

@sync_log_function_call
def delete_fighter(name):
    """Видалення бійця за ім'ям"""
    data = load_data()
    original_len = len(data)
    
    # Знаходимо бійця для логування
    fighter_to_delete = next((f for f in data if f.get("name", "").lower() == name.lower()), None)
    
    data = [f for f in data if f.get("name", "").lower() != name.lower()]
    
    if len(data) < original_len:
        save_data(data)
        if fighter_to_delete:
            logger.info(f"Бійця {name} (стиль: {fighter_to_delete.get('style')}, вік: {fighter_to_delete.get('age')}) видалено")
        else:
            logger.info(f"Бійця {name} видалено")
        return True
    else:
        logger.warning(f"Бійця {name} не знайдено для видалення")
        return False

@sync_log_function_call
def get_all_fighters():
    """Отримання списку всіх бійців"""
    data = load_data()
    logger.debug(f"Отримано список з {len(data)} бійців")
    return data

@sync_log_function_call
def get_fighter_by_name(name):
    """Отримання бійця за ім'ям"""
    data = load_data()
    fighter = next((f for f in data if f.get("name", "").lower() == name.lower()), None)
    if fighter:
        logger.debug(f"Знайдено бійця: {name}")
    else:
        logger.debug(f"Бійця {name} не знайдено")
    return fighter

@sync_log_function_call
def count_fighters():
    """Підрахунок кількості бійців"""
    count = len(load_data())
    logger.info(f"Загальна кількість бійців: {count}")
    return count

@sync_log_function_call
def clear_all_fighters():
    """Очищення всіх бійців (для тестування)"""
    save_data([])
    logger.warning("Всіх бійців видалено з бази")