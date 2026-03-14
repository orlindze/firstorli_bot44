import logging 

logger = logging.getLogger(__name__)


from pydantic import BaseModel, Field, field_validator
import logging

logger = logging.getLogger(__name__)

class Fighter(BaseModel):
    """Модель бійця з валідацією Pydantic"""
    name: str = Field(..., min_length=2, max_length=50, description="Ім'я бійця")
    style: str = Field(..., min_length=2, max_length=30, description="Стиль бою")
    age: int = Field(..., ge=10, le=100, description="Вік бійця (10-100)")

    @field_validator('name')
    @classmethod
    def validate_name(cls, v):
        """Додаткова валідація імені"""
        if not v.strip():
            raise ValueError("Ім'я не може бути порожнім")
        if not all(x.isalpha() or x.isspace() or x in ".-' " for x in v):
            raise ValueError("Ім'я може містити тільки літери, пробіли, крапки, дефіси та апострофи")
        return v.strip()

    @field_validator('style')
    @classmethod
    def validate_style(cls, v):
        """Додаткова валідація стилю"""
        if not v.strip():
            raise ValueError("Стиль не може бути порожнім")
        return v.strip()

    def dict(self, *args, **kwargs):
        """Конвертація в словник для збереження"""
        return {
            "name": self.name,
            "style": self.style,
            "age": self.age
        }