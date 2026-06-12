from datetime import datetime
from app.repositories.category_repository import CategoryRepository
from app.models.category_model import Category


class CategoryService:
    @staticmethod
    def get_all():
        return [Category(c) for c in CategoryRepository.find_all()]

    @staticmethod
    def get_by_id(cat_id):
        data = CategoryRepository.find_by_id(cat_id)
        return Category(data) if data else None

    @staticmethod
    def create(name, description=""):
        if CategoryRepository.find_by_name(name):
            return False, "Category already exists."
        CategoryRepository.create({
            "name": name, "description": description, "created_at": datetime.utcnow()
        })
        return True, "Category created."

    @staticmethod
    def update(cat_id, name, description):
        CategoryRepository.update(cat_id, {"name": name, "description": description})
        return True, "Category updated."

    @staticmethod
    def delete(cat_id):
        CategoryRepository.delete(cat_id)
        return True, "Category deleted."

    @staticmethod
    def count():
        return CategoryRepository.count()
