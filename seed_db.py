"""
S.K Repair — Full seed script
Inserts all phone brands, models, and pricing data.
Run: python seed_db.py
"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL"))

# ──────────────────────────────────────────────────────────────
# PRICING DATA
# Format: (service_id, brand, model, min_price, max_price)
# service_id: 1=Screen, 2=Battery, 3=Charging Port, 4=Water, 5=Software
# ──────────────────────────────────────────────────────────────

PRICING_DATA = [

    # ── SAMSUNG ────────────────────────────────────────────────
    # Galaxy S Series
    (1,"Samsung","Galaxy S24 Ultra",8000,12000),(2,"Samsung","Galaxy S24 Ultra",1500,2000),(3,"Samsung","Galaxy S24 Ultra",600,900),(4,"Samsung","Galaxy S24 Ultra",1500,2500),(5,"Samsung","Galaxy S24 Ultra",500,800),
    (1,"Samsung","Galaxy S24+",7000,10000),     (2,"Samsung","Galaxy S24+",1400,1800),     (3,"Samsung","Galaxy S24+",600,900),     (4,"Samsung","Galaxy S24+",1500,2500),     (5,"Samsung","Galaxy S24+",500,800),
    (1,"Samsung","Galaxy S24",6000,9000),       (2,"Samsung","Galaxy S24",1300,1700),      (3,"Samsung","Galaxy S24",600,900),      (4,"Samsung","Galaxy S24",1500,2500),      (5,"Samsung","Galaxy S24",500,800),
    (1,"Samsung","Galaxy S23 Ultra",7000,11000),(2,"Samsung","Galaxy S23 Ultra",1400,1900),(3,"Samsung","Galaxy S23 Ultra",600,900),(4,"Samsung","Galaxy S23 Ultra",1500,2500),(5,"Samsung","Galaxy S23 Ultra",500,800),
    (1,"Samsung","Galaxy S23+",6000,9000),      (2,"Samsung","Galaxy S23+",1300,1700),     (3,"Samsung","Galaxy S23+",600,900),
    (1,"Samsung","Galaxy S23",5000,7000),       (2,"Samsung","Galaxy S23",1200,1800),      (3,"Samsung","Galaxy S23",500,800),
    (1,"Samsung","Galaxy S22",4500,6500),       (2,"Samsung","Galaxy S22",1100,1600),      (3,"Samsung","Galaxy S22",500,800),
    (1,"Samsung","Galaxy S21",4000,6000),       (2,"Samsung","Galaxy S21",1000,1500),      (3,"Samsung","Galaxy S21",500,800),
    (1,"Samsung","Galaxy S20",3500,5500),       (2,"Samsung","Galaxy S20",900,1400),       (3,"Samsung","Galaxy S20",500,800),
    # Galaxy A Series
    (1,"Samsung","Galaxy A55",3000,4500),(2,"Samsung","Galaxy A55",900,1300),(3,"Samsung","Galaxy A55",400,700),(4,"Samsung","Galaxy A55",800,1500),(5,"Samsung","Galaxy A55",300,600),
    (1,"Samsung","Galaxy A54",2500,3500),(2,"Samsung","Galaxy A54",800,1200),(3,"Samsung","Galaxy A54",400,700),(4,"Samsung","Galaxy A54",800,1500),(5,"Samsung","Galaxy A54",300,600),
    (1,"Samsung","Galaxy A35",2200,3200),(2,"Samsung","Galaxy A35",750,1100),(3,"Samsung","Galaxy A35",400,700),
    (1,"Samsung","Galaxy A34",2000,3000),(2,"Samsung","Galaxy A34",700,1100),(3,"Samsung","Galaxy A34",400,700),
    (1,"Samsung","Galaxy A25",1800,2800),(2,"Samsung","Galaxy A25",650,1000),(3,"Samsung","Galaxy A25",400,650),
    (1,"Samsung","Galaxy A24",1700,2600),(2,"Samsung","Galaxy A24",650,1000),(3,"Samsung","Galaxy A24",400,650),
    (1,"Samsung","Galaxy A15",1500,2200),(2,"Samsung","Galaxy A15",600,900), (3,"Samsung","Galaxy A15",350,600),
    (1,"Samsung","Galaxy A14",1400,2100),(2,"Samsung","Galaxy A14",550,850), (3,"Samsung","Galaxy A14",350,600),
    (1,"Samsung","Galaxy A05s",1200,1800),(2,"Samsung","Galaxy A05s",500,800),(3,"Samsung","Galaxy A05s",350,550),
    (1,"Samsung","Galaxy A05",1100,1700),(2,"Samsung","Galaxy A05",500,750), (3,"Samsung","Galaxy A05",350,550),
    # Galaxy M Series
    (1,"Samsung","Galaxy M55",2800,4000),(2,"Samsung","Galaxy M55",800,1200),(3,"Samsung","Galaxy M55",400,700),
    (1,"Samsung","Galaxy M54",2500,3500),(2,"Samsung","Galaxy M54",800,1100),(3,"Samsung","Galaxy M54",400,700),
    (1,"Samsung","Galaxy M34",1800,2500),(2,"Samsung","Galaxy M34",600,900), (3,"Samsung","Galaxy M34",350,600),
    (1,"Samsung","Galaxy M33",1700,2400),(2,"Samsung","Galaxy M33",600,900), (3,"Samsung","Galaxy M33",350,600),
    (1,"Samsung","Galaxy M14",1300,1900),(2,"Samsung","Galaxy M14",550,800), (3,"Samsung","Galaxy M14",350,550),
    (1,"Samsung","Galaxy M13",1200,1800),(2,"Samsung","Galaxy M13",500,800), (3,"Samsung","Galaxy M13",350,550),
    # Galaxy F Series
    (1,"Samsung","Galaxy F55",2500,3500),(2,"Samsung","Galaxy F55",750,1100),(3,"Samsung","Galaxy F55",400,650),
    (1,"Samsung","Galaxy F54",2200,3200),(2,"Samsung","Galaxy F54",700,1000),(3,"Samsung","Galaxy F54",400,650),
    (1,"Samsung","Galaxy F34",1800,2600),(2,"Samsung","Galaxy F34",650,950), (3,"Samsung","Galaxy F34",350,600),
    (1,"Samsung","Galaxy F15",1300,1900),(2,"Samsung","Galaxy F15",550,800), (3,"Samsung","Galaxy F15",350,550),
    (1,"Samsung","Galaxy F14",1200,1800),(2,"Samsung","Galaxy F14",500,750), (3,"Samsung","Galaxy F14",350,550),

    # ── VIVO ───────────────────────────────────────────────────
    # V Series
    (1,"Vivo","V30 Pro",3500,5000),(2,"Vivo","V30 Pro",900,1300),(3,"Vivo","V30 Pro",450,700),(4,"Vivo","V30 Pro",800,1500),(5,"Vivo","V30 Pro",300,600),
    (1,"Vivo","V30",3000,4500),    (2,"Vivo","V30",850,1200),    (3,"Vivo","V30",450,700),
    (1,"Vivo","V29 Pro",2800,4000),(2,"Vivo","V29 Pro",800,1200),(3,"Vivo","V29 Pro",400,700),
    (1,"Vivo","V29",2200,3200),    (2,"Vivo","V29",700,1000),    (3,"Vivo","V29",400,650),    (4,"Vivo","V29",700,1300),(5,"Vivo","V29",300,500),
    (1,"Vivo","V27 Pro",2200,3200),(2,"Vivo","V27 Pro",700,1000),(3,"Vivo","V27 Pro",400,650),
    (1,"Vivo","V27",2000,2800),    (2,"Vivo","V27",600,900),     (3,"Vivo","V27",400,650),
    (1,"Vivo","V25 Pro",2000,2800),(2,"Vivo","V25 Pro",650,950), (3,"Vivo","V25 Pro",400,650),
    (1,"Vivo","V25",1800,2600),    (2,"Vivo","V25",600,900),     (3,"Vivo","V25",380,630),
    (1,"Vivo","V23 Pro",1900,2700),(2,"Vivo","V23 Pro",650,950), (3,"Vivo","V23 Pro",380,630),
    (1,"Vivo","V23",1700,2500),    (2,"Vivo","V23",600,850),     (3,"Vivo","V23",380,620),
    # Y Series
    (1,"Vivo","Y200",2000,3000),(2,"Vivo","Y200",700,1000),(3,"Vivo","Y200",400,650),
    (1,"Vivo","Y100",1500,2200),(2,"Vivo","Y100",500,800), (3,"Vivo","Y100",350,600),
    (1,"Vivo","Y78",1800,2600), (2,"Vivo","Y78",600,900),  (3,"Vivo","Y78",380,630),
    (1,"Vivo","Y56",1500,2200), (2,"Vivo","Y56",550,800),  (3,"Vivo","Y56",350,600),
    (1,"Vivo","Y36",1400,2100), (2,"Vivo","Y36",500,750),  (3,"Vivo","Y36",350,580),
    (1,"Vivo","Y22",1200,1800), (2,"Vivo","Y22",450,700),  (3,"Vivo","Y22",350,550),
    (1,"Vivo","Y16",1100,1700), (2,"Vivo","Y16",400,650),  (3,"Vivo","Y16",320,520),
    (1,"Vivo","Y15s",1000,1500),(2,"Vivo","Y15s",380,600), (3,"Vivo","Y15s",300,500),
    # T Series
    (1,"Vivo","T3 Pro",2500,3500),(2,"Vivo","T3 Pro",750,1100),(3,"Vivo","T3 Pro",400,650),
    (1,"Vivo","T3",2000,2900),    (2,"Vivo","T3",650,950),     (3,"Vivo","T3",380,630),
    (1,"Vivo","T2 Pro",2000,2800),(2,"Vivo","T2 Pro",650,950), (3,"Vivo","T2 Pro",380,630),
    (1,"Vivo","T2",1800,2600),    (2,"Vivo","T2",600,900),     (3,"Vivo","T2",360,610),
    (1,"Vivo","T1 Pro",1700,2400),(2,"Vivo","T1 Pro",580,880), (3,"Vivo","T1 Pro",350,600),
    (1,"Vivo","T1",1500,2200),    (2,"Vivo","T1",550,820),     (3,"Vivo","T1",350,580),

    # ── REALME ─────────────────────────────────────────────────
    # Number Series
    (1,"Realme","Realme 12 Pro+",2800,4000),(2,"Realme","Realme 12 Pro+",800,1200),(3,"Realme","Realme 12 Pro+",400,700),(4,"Realme","Realme 12 Pro+",700,1300),(5,"Realme","Realme 12 Pro+",300,600),
    (1,"Realme","Realme 12 Pro",2500,3500), (2,"Realme","Realme 12 Pro",750,1100), (3,"Realme","Realme 12 Pro",400,700),
    (1,"Realme","Realme 12",2000,3000),     (2,"Realme","Realme 12",650,950),      (3,"Realme","Realme 12",380,630),
    (1,"Realme","Realme 11 Pro+",2500,3500),(2,"Realme","Realme 11 Pro+",750,1100),(3,"Realme","Realme 11 Pro+",400,700),
    (1,"Realme","Realme 11 Pro",2000,3000), (2,"Realme","Realme 11 Pro",600,900),  (3,"Realme","Realme 11 Pro",350,600),(4,"Realme","Realme 11 Pro",600,1200),(5,"Realme","Realme 11 Pro",300,500),
    (1,"Realme","Realme 11",1800,2600),     (2,"Realme","Realme 11",600,880),      (3,"Realme","Realme 11",350,580),
    (1,"Realme","Realme 10 Pro+",2200,3200),(2,"Realme","Realme 10 Pro+",700,1000),(3,"Realme","Realme 10 Pro+",380,630),
    (1,"Realme","Realme 10 Pro",2000,2800), (2,"Realme","Realme 10 Pro",650,950),  (3,"Realme","Realme 10 Pro",360,620),
    (1,"Realme","Realme 10",1700,2400),     (2,"Realme","Realme 10",580,880),      (3,"Realme","Realme 10",350,590),
    # C Series
    (1,"Realme","Realme C67",1600,2400),(2,"Realme","Realme C67",580,870),(3,"Realme","Realme C67",350,580),
    (1,"Realme","Realme C65",1500,2200),(2,"Realme","Realme C65",550,820),(3,"Realme","Realme C65",340,570),
    (1,"Realme","Realme C63",1400,2100),(2,"Realme","Realme C63",520,790),(3,"Realme","Realme C63",330,560),
    (1,"Realme","Realme C55",1500,2200),(2,"Realme","Realme C55",500,750),(3,"Realme","Realme C55",330,560),
    (1,"Realme","Realme C53",1300,1900),(2,"Realme","Realme C53",480,730),(3,"Realme","Realme C53",320,540),
    (1,"Realme","Realme C51",1200,1800),(2,"Realme","Realme C51",460,710),(3,"Realme","Realme C51",320,530),
    (1,"Realme","Realme C35",1200,1800),(2,"Realme","Realme C35",450,700),(3,"Realme","Realme C35",320,530),
    (1,"Realme","Realme C33",1100,1700),(2,"Realme","Realme C33",430,680),(3,"Realme","Realme C33",310,520),
    (1,"Realme","Realme C30",1000,1600),(2,"Realme","Realme C30",420,660),(3,"Realme","Realme C30",300,510),
    # Narzo Series
    (1,"Realme","Narzo 70 Pro",2200,3200),(2,"Realme","Narzo 70 Pro",700,1000),(3,"Realme","Narzo 70 Pro",380,630),
    (1,"Realme","Narzo 70",1900,2700),    (2,"Realme","Narzo 70",650,950),     (3,"Realme","Narzo 70",360,610),
    (1,"Realme","Narzo 60 Pro",2200,3200),(2,"Realme","Narzo 60 Pro",700,1000),(3,"Realme","Narzo 60 Pro",380,630),
    (1,"Realme","Narzo 60",1800,2600),    (2,"Realme","Narzo 60",600,900),     (3,"Realme","Narzo 60",360,610),
    (1,"Realme","Narzo 50 Pro",1800,2600),(2,"Realme","Narzo 50 Pro",600,880), (3,"Realme","Narzo 50 Pro",350,600),
    (1,"Realme","Narzo 50",1500,2200),    (2,"Realme","Narzo 50",550,820),     (3,"Realme","Narzo 50",340,580),

    # ── REDMI ──────────────────────────────────────────────────
    # Note Series
    (1,"Redmi","Note 13 Pro+ 5G",3000,4500),(2,"Redmi","Note 13 Pro+ 5G",900,1300),(3,"Redmi","Note 13 Pro+ 5G",450,750),(4,"Redmi","Note 13 Pro+ 5G",800,1500),(5,"Redmi","Note 13 Pro+ 5G",300,600),
    (1,"Redmi","Note 13 Pro",2000,3000),    (2,"Redmi","Note 13 Pro",600,900),      (3,"Redmi","Note 13 Pro",350,600),    (4,"Redmi","Note 13 Pro",600,1200),(5,"Redmi","Note 13 Pro",300,500),
    (1,"Redmi","Note 13",1700,2500),        (2,"Redmi","Note 13",580,870),          (3,"Redmi","Note 13",350,580),
    (1,"Redmi","Note 12 Pro+",2500,3500),   (2,"Redmi","Note 12 Pro+",750,1100),    (3,"Redmi","Note 12 Pro+",400,670),
    (1,"Redmi","Note 12 Pro",2200,3200),    (2,"Redmi","Note 12 Pro",700,1000),     (3,"Redmi","Note 12 Pro",380,640),
    (1,"Redmi","Note 12",1600,2400),        (2,"Redmi","Note 12",500,800),          (3,"Redmi","Note 12",350,580),
    (1,"Redmi","Note 11 Pro",2000,3000),    (2,"Redmi","Note 11 Pro",650,950),      (3,"Redmi","Note 11 Pro",370,620),
    (1,"Redmi","Note 11",1500,2200),        (2,"Redmi","Note 11",550,820),          (3,"Redmi","Note 11",340,570),
    (1,"Redmi","Note 10 Pro",1800,2600),    (2,"Redmi","Note 10 Pro",600,880),      (3,"Redmi","Note 10 Pro",360,600),
    (1,"Redmi","Note 10",1400,2100),        (2,"Redmi","Note 10",520,790),          (3,"Redmi","Note 10",340,570),
    # Number Series
    (1,"Redmi","Redmi 13C",1200,1800),(2,"Redmi","Redmi 13C",470,720),(3,"Redmi","Redmi 13C",320,530),
    (1,"Redmi","Redmi 12C",1200,1800),(2,"Redmi","Redmi 12C",450,700),(3,"Redmi","Redmi 12C",310,520),
    (1,"Redmi","Redmi 12",1400,2100), (2,"Redmi","Redmi 12",500,760), (3,"Redmi","Redmi 12",330,550),
    (1,"Redmi","Redmi 11A",1000,1600),(2,"Redmi","Redmi 11A",420,650),(3,"Redmi","Redmi 11A",300,500),
    (1,"Redmi","Redmi 10C",1100,1700),(2,"Redmi","Redmi 10C",440,680),(3,"Redmi","Redmi 10C",300,500),
    (1,"Redmi","Redmi 10A",1000,1500),(2,"Redmi","Redmi 10A",400,650),(3,"Redmi","Redmi 10A",300,490),
    (1,"Redmi","Redmi 9",900,1400),   (2,"Redmi","Redmi 9",380,600),  (3,"Redmi","Redmi 9",290,480),
    # A Series
    (1,"Redmi","Redmi A3",1000,1500),(2,"Redmi","Redmi A3",400,630),(3,"Redmi","Redmi A3",300,490),
    (1,"Redmi","Redmi A2+",900,1400),(2,"Redmi","Redmi A2+",380,600),(3,"Redmi","Redmi A2+",290,480),
    (1,"Redmi","Redmi A2",900,1300), (2,"Redmi","Redmi A2",370,590), (3,"Redmi","Redmi A2",290,480),

    # ── OPPO ───────────────────────────────────────────────────
    # Reno Series
    (1,"Oppo","Reno 11 Pro",3000,4500),(2,"Oppo","Reno 11 Pro",900,1300),(3,"Oppo","Reno 11 Pro",450,700),(4,"Oppo","Reno 11 Pro",800,1500),(5,"Oppo","Reno 11 Pro",300,600),
    (1,"Oppo","Reno 11",2500,3500),    (2,"Oppo","Reno 11",800,1150),    (3,"Oppo","Reno 11",430,680),
    (1,"Oppo","Reno 10 Pro+",3000,4500),(2,"Oppo","Reno 10 Pro+",900,1300),(3,"Oppo","Reno 10 Pro+",450,700),
    (1,"Oppo","Reno 10 Pro",2500,3800),(2,"Oppo","Reno 10 Pro",800,1200), (3,"Oppo","Reno 10 Pro",430,680),
    (1,"Oppo","Reno 10",2000,3000),    (2,"Oppo","Reno 10",700,1000),    (3,"Oppo","Reno 10",400,650),
    (1,"Oppo","Reno 8 Pro",2200,3200), (2,"Oppo","Reno 8 Pro",720,1050), (3,"Oppo","Reno 8 Pro",400,660),
    (1,"Oppo","Reno 8",2000,2900),     (2,"Oppo","Reno 8",680,1000),     (3,"Oppo","Reno 8",390,640),
    # A Series
    (1,"Oppo","A79",1800,2600),(2,"Oppo","A79",620,920),(3,"Oppo","A79",370,620),
    (1,"Oppo","A78",1700,2500),(2,"Oppo","A78",600,900),(3,"Oppo","A78",360,610),
    (1,"Oppo","A58",1500,2200),(2,"Oppo","A58",560,840),(3,"Oppo","A58",350,590),
    (1,"Oppo","A57",1400,2100),(2,"Oppo","A57",540,810),(3,"Oppo","A57",340,580),
    (1,"Oppo","A38",1300,1900),(2,"Oppo","A38",500,760),(3,"Oppo","A38",330,560),
    (1,"Oppo","A18",1100,1700),(2,"Oppo","A18",460,700),(3,"Oppo","A18",320,530),
    # F Series
    (1,"Oppo","F25 Pro",2500,3500),(2,"Oppo","F25 Pro",780,1150),(3,"Oppo","F25 Pro",410,670),
    (1,"Oppo","F23",2000,3000),    (2,"Oppo","F23",700,1020),    (3,"Oppo","F23",390,650),
    (1,"Oppo","F21 Pro",1900,2800),(2,"Oppo","F21 Pro",670,990), (3,"Oppo","F21 Pro",380,630),

    # ── OnePlus ────────────────────────────────────────────────
    (1,"OnePlus","12 Pro",7000,10000),(2,"OnePlus","12 Pro",1400,1900),(3,"OnePlus","12 Pro",600,900),(4,"OnePlus","12 Pro",1500,2500),(5,"OnePlus","12 Pro",500,800),
    (1,"OnePlus","12",6000,8500),    (2,"OnePlus","12",1300,1750),    (3,"OnePlus","12",580,880),
    (1,"OnePlus","11 Pro",5500,8000),(2,"OnePlus","11 Pro",1250,1700),(3,"OnePlus","11 Pro",560,860),
    (1,"OnePlus","11",5000,7000),    (2,"OnePlus","11",1200,1650),    (3,"OnePlus","11",550,840),
    (1,"OnePlus","Nord 3",3000,4500),(2,"OnePlus","Nord 3",900,1300), (3,"OnePlus","Nord 3",450,700),
    (1,"OnePlus","Nord 2T",2500,3800),(2,"OnePlus","Nord 2T",800,1200),(3,"OnePlus","Nord 2T",430,680),
    (1,"OnePlus","Nord CE 3",2000,3000),(2,"OnePlus","Nord CE 3",700,1020),(3,"OnePlus","Nord CE 3",400,650),
    (1,"OnePlus","Nord CE 3 Lite",1600,2400),(2,"OnePlus","Nord CE 3 Lite",600,900),(3,"OnePlus","Nord CE 3 Lite",380,620),
    (1,"OnePlus","10 Pro",4500,6500),(2,"OnePlus","10 Pro",1100,1600),(3,"OnePlus","10 Pro",530,820),
    (1,"OnePlus","10T",4000,6000),   (2,"OnePlus","10T",1050,1550),   (3,"OnePlus","10T",520,810),
    (1,"OnePlus","9 Pro",4000,6000), (2,"OnePlus","9 Pro",1000,1500), (3,"OnePlus","9 Pro",510,800),
    (1,"OnePlus","9",3500,5000),     (2,"OnePlus","9",950,1400),      (3,"OnePlus","9",500,790),

    # ── Apple iPhone ───────────────────────────────────────────
    (1,"Apple","iPhone 15 Pro Max",15000,22000),(2,"Apple","iPhone 15 Pro Max",3000,4500),(3,"Apple","iPhone 15 Pro Max",1200,1800),(4,"Apple","iPhone 15 Pro Max",3000,5000),(5,"Apple","iPhone 15 Pro Max",1000,1500),
    (1,"Apple","iPhone 15 Pro",12000,18000),    (2,"Apple","iPhone 15 Pro",2800,4200),    (3,"Apple","iPhone 15 Pro",1100,1700),
    (1,"Apple","iPhone 15 Plus",10000,15000),   (2,"Apple","iPhone 15 Plus",2600,3900),   (3,"Apple","iPhone 15 Plus",1000,1600),
    (1,"Apple","iPhone 15",9000,13000),         (2,"Apple","iPhone 15",2500,3700),        (3,"Apple","iPhone 15",1000,1500),
    (1,"Apple","iPhone 14 Pro Max",12000,18000),(2,"Apple","iPhone 14 Pro Max",2700,4000),(3,"Apple","iPhone 14 Pro Max",1000,1600),
    (1,"Apple","iPhone 14 Pro",10000,15000),    (2,"Apple","iPhone 14 Pro",2500,3800),    (3,"Apple","iPhone 14 Pro",1000,1500),
    (1,"Apple","iPhone 14 Plus",8500,13000),    (2,"Apple","iPhone 14 Plus",2300,3500),   (3,"Apple","iPhone 14 Plus",950,1500),
    (1,"Apple","iPhone 14",7500,11000),         (2,"Apple","iPhone 14",2200,3300),        (3,"Apple","iPhone 14",950,1450),
    (1,"Apple","iPhone 13 Pro Max",10000,15000),(2,"Apple","iPhone 13 Pro Max",2500,3700),(3,"Apple","iPhone 13 Pro Max",950,1450),
    (1,"Apple","iPhone 13 Pro",8500,13000),     (2,"Apple","iPhone 13 Pro",2300,3500),    (3,"Apple","iPhone 13 Pro",900,1400),
    (1,"Apple","iPhone 13",7000,10000),         (2,"Apple","iPhone 13",2000,3000),        (3,"Apple","iPhone 13",900,1350),
    (1,"Apple","iPhone 13 Mini",6500,9500),     (2,"Apple","iPhone 13 Mini",1900,2900),   (3,"Apple","iPhone 13 Mini",900,1350),
    (1,"Apple","iPhone 12 Pro Max",8000,12000), (2,"Apple","iPhone 12 Pro Max",2000,3000),(3,"Apple","iPhone 12 Pro Max",850,1300),
    (1,"Apple","iPhone 12 Pro",7000,10000),     (2,"Apple","iPhone 12 Pro",1900,2800),    (3,"Apple","iPhone 12 Pro",850,1300),
    (1,"Apple","iPhone 12",5500,8500),          (2,"Apple","iPhone 12",1800,2700),        (3,"Apple","iPhone 12",800,1250),
    (1,"Apple","iPhone 11 Pro Max",6000,9000),  (2,"Apple","iPhone 11 Pro Max",1700,2600),(3,"Apple","iPhone 11 Pro Max",800,1200),
    (1,"Apple","iPhone 11 Pro",5000,7500),      (2,"Apple","iPhone 11 Pro",1600,2400),    (3,"Apple","iPhone 11 Pro",780,1180),
    (1,"Apple","iPhone 11",4000,6000),          (2,"Apple","iPhone 11",1500,2200),        (3,"Apple","iPhone 11",750,1150),
    (1,"Apple","iPhone XS Max",3500,5500),      (2,"Apple","iPhone XS Max",1400,2100),    (3,"Apple","iPhone XS Max",700,1100),
    (1,"Apple","iPhone XR",3000,4500),          (2,"Apple","iPhone XR",1300,2000),        (3,"Apple","iPhone XR",700,1050),
    (1,"Apple","iPhone SE (3rd Gen)",3000,4500),(2,"Apple","iPhone SE (3rd Gen)",1300,2000),(3,"Apple","iPhone SE (3rd Gen)",700,1050),

    # ── Motorola ───────────────────────────────────────────────
    (1,"Motorola","Edge 40 Pro",4000,6000),(2,"Motorola","Edge 40 Pro",1100,1600),(3,"Motorola","Edge 40 Pro",500,800),(4,"Motorola","Edge 40 Pro",900,1600),(5,"Motorola","Edge 40 Pro",400,700),
    (1,"Motorola","Edge 40",3000,4500),    (2,"Motorola","Edge 40",950,1400),     (3,"Motorola","Edge 40",470,750),
    (1,"Motorola","Edge 30 Pro",3000,4500),(2,"Motorola","Edge 30 Pro",950,1400), (3,"Motorola","Edge 30 Pro",470,750),
    (1,"Motorola","Edge 30",2500,3800),    (2,"Motorola","Edge 30",850,1250),     (3,"Motorola","Edge 30",450,720),
    (1,"Motorola","G84",2000,3000),        (2,"Motorola","G84",700,1020),         (3,"Motorola","G84",400,640),
    (1,"Motorola","G73",1800,2700),        (2,"Motorola","G73",650,970),          (3,"Motorola","G73",380,620),
    (1,"Motorola","G54",1700,2500),        (2,"Motorola","G54",620,930),          (3,"Motorola","G54",370,610),
    (1,"Motorola","G34",1400,2100),        (2,"Motorola","G34",540,820),          (3,"Motorola","G34",340,570),
    (1,"Motorola","G24",1300,1900),        (2,"Motorola","G24",510,780),          (3,"Motorola","G24",330,550),
    (1,"Motorola","G14",1100,1700),        (2,"Motorola","G14",470,720),          (3,"Motorola","G14",320,530),
    (1,"Motorola","G04",900,1400),         (2,"Motorola","G04",430,670),          (3,"Motorola","G04",300,500),
    (1,"Motorola","E13",800,1300),         (2,"Motorola","E13",400,630),          (3,"Motorola","E13",290,480),

    # ── Nokia ──────────────────────────────────────────────────
    (1,"Nokia","G42",1400,2100),(2,"Nokia","G42",520,790),(3,"Nokia","G42",330,550),(4,"Nokia","G42",600,1100),(5,"Nokia","G42",300,500),
    (1,"Nokia","G21",1200,1800),(2,"Nokia","G21",470,720),(3,"Nokia","G21",310,520),
    (1,"Nokia","C32",1100,1700),(2,"Nokia","C32",450,690),(3,"Nokia","C32",300,510),
    (1,"Nokia","C22",1000,1500),(2,"Nokia","C22",420,660),(3,"Nokia","C22",300,490),
    (1,"Nokia","C12",900,1400), (2,"Nokia","C12",400,630),(3,"Nokia","C12",290,480),
    (1,"Nokia","105",500,900),  (2,"Nokia","105",300,500),(3,"Nokia","105",250,400),
    (1,"Nokia","110",500,900),  (2,"Nokia","110",300,500),(3,"Nokia","110",250,400),

    # ── Poco ───────────────────────────────────────────────────
    (1,"Poco","X6 Pro",3000,4500),(2,"Poco","X6 Pro",900,1300),(3,"Poco","X6 Pro",450,720),(4,"Poco","X6 Pro",800,1500),(5,"Poco","X6 Pro",300,600),
    (1,"Poco","X6",2500,3800),   (2,"Poco","X6",800,1200),    (3,"Poco","X6",430,690),
    (1,"Poco","X5 Pro",2500,3700),(2,"Poco","X5 Pro",780,1170),(3,"Poco","X5 Pro",420,680),
    (1,"Poco","X5",2000,3000),   (2,"Poco","X5",700,1040),    (3,"Poco","X5",400,650),
    (1,"Poco","M6 Pro",1800,2700),(2,"Poco","M6 Pro",640,960), (3,"Poco","M6 Pro",370,620),
    (1,"Poco","M6",1500,2200),   (2,"Poco","M6",580,880),     (3,"Poco","M6",350,590),
    (1,"Poco","C65",1200,1800),  (2,"Poco","C65",480,730),    (3,"Poco","C65",320,530),
    (1,"Poco","C55",1100,1700),  (2,"Poco","C55",460,700),    (3,"Poco","C55",310,520),

    # ── iQOO ───────────────────────────────────────────────────
    (1,"iQOO","12 Pro",5000,7500),(2,"iQOO","12 Pro",1300,1850),(3,"iQOO","12 Pro",560,870),(4,"iQOO","12 Pro",1000,1800),(5,"iQOO","12 Pro",400,700),
    (1,"iQOO","12",4500,6500),   (2,"iQOO","12",1200,1700),    (3,"iQOO","12",540,840),
    (1,"iQOO","Neo 9 Pro",3000,4500),(2,"iQOO","Neo 9 Pro",950,1400),(3,"iQOO","Neo 9 Pro",460,730),
    (1,"iQOO","Neo 9",2500,3800),(2,"iQOO","Neo 9",850,1250),  (3,"iQOO","Neo 9",440,710),
    (1,"iQOO","Z9 Pro",2500,3800),(2,"iQOO","Z9 Pro",820,1220),(3,"iQOO","Z9 Pro",430,700),
    (1,"iQOO","Z9",2000,3000),   (2,"iQOO","Z9",730,1090),    (3,"iQOO","Z9",410,670),
    (1,"iQOO","Z7 Pro",2200,3200),(2,"iQOO","Z7 Pro",760,1130),(3,"iQOO","Z7 Pro",420,680),
    (1,"iQOO","Z7",1800,2700),   (2,"iQOO","Z7",670,1000),    (3,"iQOO","Z7",390,640),
]

# ──────────────────────────────────────────────────────────────
with engine.connect() as conn:
    # 1. Clear pricing only (services stay — bookings reference them)
    conn.execute(text("DELETE FROM pricing"))
    conn.commit()
    print("🗑️  Old pricing cleared")

    # 2. Upsert services
    conn.execute(text("""
        INSERT INTO services (id, name, description) VALUES
        (1, 'Screen Replacement',  'Replace cracked or damaged display'),
        (2, 'Battery Replacement', 'Replace old or swollen battery'),
        (3, 'Charging Port Repair','Fix loose or non-working charging port'),
        (4, 'Water Damage Repair', 'Clean and repair water/moisture damage'),
        (5, 'Software Fixing',     'Factory reset, flashing, virus removal')
        ON CONFLICT (id) DO UPDATE
            SET name = EXCLUDED.name,
                description = EXCLUDED.description
    """))
    conn.commit()
    print("✅ Services upserted (5 rows)")

    # 3. Insert all pricing rows
    rows_inserted = 0
    for batch_start in range(0, len(PRICING_DATA), 200):
        batch = PRICING_DATA[batch_start:batch_start+200]
        values = ",".join(
            f"({s},'{b}','{m}',{mn},{mx})"
            for s,b,m,mn,mx in batch
        )
        conn.execute(text(
            f"INSERT INTO pricing (service_id, brand, model, min_price, max_price) VALUES {values}"
        ))
        conn.commit()
        rows_inserted += len(batch)

    print(f"✅ Pricing inserted: {rows_inserted} rows")

    # 4. Summary by brand
    print("\n📊 Brands & Model Count:")
    brands = conn.execute(text(
        "SELECT brand, COUNT(DISTINCT model) as models FROM pricing GROUP BY brand ORDER BY brand"
    )).fetchall()
    for b in brands:
        print(f"   • {b[0]:<12} {b[1]} models")

    total_pricing = conn.execute(text("SELECT COUNT(*) FROM pricing")).scalar()
    print(f"\n✅ Total pricing rows: {total_pricing}")
    print("✅ Seed complete!\n")
