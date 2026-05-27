import asyncio
import os
import sys

# Ensure backend directory is in path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "backend"))

from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import SessionLocal
from app.models.user import User
from app.models.vehicle import Vehicle
from app.core.security import get_password_hash

async def seed_data():
    async with SessionLocal() as db:
        # Create superuser
        admin_email = "admin@grupoaldebaran.com.br"
        existing_admin = await db.execute(
            User.__table__.select().where(User.email == admin_email)
        )
        if not existing_admin.first():
            print("Creating admin user...")
            admin_user = User(
                email=admin_email,
                hashed_password=get_password_hash("admin123"),
                full_name="Administrador Aldebaran",
                is_superuser=True,
                is_active=True
            )
            db.add(admin_user)
            await db.commit()
        else:
            print("Admin user already exists.")

        # Create driver
        driver_email = "motorista@grupoaldebaran.com.br"
        existing_driver = await db.execute(
            User.__table__.select().where(User.email == driver_email)
        )
        if not existing_driver.first():
            print("Creating driver user...")
            driver_user = User(
                email=driver_email,
                hashed_password=get_password_hash("motorista123"),
                full_name="Motorista Padrão",
                is_superuser=False,
                is_active=True
            )
            db.add(driver_user)
            await db.commit()

        # Create vehicles
        vehicles_data = [
            {"plate": "ALD-1001", "model": "Sprinter 416", "brand": "Mercedes-Benz", "year": 2023, "color": "Branco"},
            {"plate": "ALD-1002", "model": "Fiorino", "brand": "Fiat", "year": 2022, "color": "Branco"},
            {"plate": "ALD-1003", "model": "Ducato", "brand": "Fiat", "year": 2021, "color": "Prata"},
        ]
        
        for v_data in vehicles_data:
            existing_vehicle = await db.execute(
                Vehicle.__table__.select().where(Vehicle.plate == v_data["plate"])
            )
            if not existing_vehicle.first():
                print(f"Creating vehicle {v_data['plate']}...")
                vehicle = Vehicle(**v_data)
                db.add(vehicle)
        
        await db.commit()
        print("Database seeded successfully!")

if __name__ == "__main__":
    asyncio.run(seed_data())
