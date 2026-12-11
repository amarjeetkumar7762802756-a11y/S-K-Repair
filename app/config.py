"""
S.K Repair — App Configuration
Loads settings from .env file using python-dotenv.
"""
import os
from dotenv import load_dotenv

# Load .env from project root
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))


class Settings:
    DATABASE_URL: str  = os.getenv("DATABASE_URL", "")
    SHOP_NAME:    str  = os.getenv("SHOP_NAME",    "S.K Repair")
    SHOP_UPI_ID:  str  = os.getenv("SHOP_UPI_ID",  "shankarmukhiya00121@okhdfcbank")
    SHOP_UPI_NAME:str  = os.getenv("SHOP_UPI_NAME","SHANKAR MUKHIYA")


settings = Settings()
