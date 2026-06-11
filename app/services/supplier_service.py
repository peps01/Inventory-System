from datetime import datetime
from app.repositories.supplier_repository import SupplierRepository
from app.models.supplier_model import Supplier


class SupplierService:
    @staticmethod
    def get_all():
        return [Supplier(s) for s in SupplierRepository.find_all()]

    @staticmethod
    def get_by_id(sup_id):
        data = SupplierRepository.find_by_id(sup_id)
        return Supplier(data) if data else None

    @staticmethod
    def create(name, contact_person, phone, email, address):
        SupplierRepository.create({
            "name": name, "contact_person": contact_person, "phone": phone,
            "email": email, "address": address, "created_at": datetime.utcnow()
        })
        return True, "Supplier created."

    @staticmethod
    def update(sup_id, name, contact_person, phone, email, address):
        SupplierRepository.update(sup_id, {
            "name": name, "contact_person": contact_person, "phone": phone,
            "email": email, "address": address
        })
        return True, "Supplier updated."

    @staticmethod
    def delete(sup_id):
        SupplierRepository.delete(sup_id)
        return True, "Supplier deleted."

    @staticmethod
    def count():
        return SupplierRepository.count()
