import random

# MOCK DATA LISTS FOR SCRAPING SIMULATION

CITIES = ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai",
          "Pune", "Kolkata", "Ahmedabad", "Jaipur", "Lucknow"]
 
SOURCES = ["Justdial", "Sulekha", "IndiaMart", "Google Maps"]
 
CATEGORIES = {
    "Restaurant": [
        "Spice Garden", "The Tandoor House", "Biryani Palace", "Curry Leaf",
        "Royal Diner", "Masala Junction", "Food Street Cafe", "The Punjabi Dhaba",
        "South Indian Delight", "Bombay Bites", "Mughal Darbar", "Saffron Kitchen",
        "The Grill House", "Namaste India", "Flavours of India"
    ],
    "Healthcare": [
        "City Care Hospital", "Apollo Clinic", "LifeLine Medical Center",
        "Sunrise Hospital", "Medicare Clinic", "HealthFirst Hospital",
        "Wellness Care Center", "MediPoint Clinic", "CureWell Hospital",
        "Family Health Center", "Metro Hospital", "Prime Care Clinic",
        "Healing Touch Hospital", "Hope Medical Center", "Care Plus Clinic"
    ],
    "Education": [
        "Bright Future Academy", "Knowledge Hub Institute", "Excel Coaching Center",
        "Smart Kids School", "Learn & Grow Academy", "Success Point Institute",
        "Pioneer Public School", "Wisdom Tree Academy", "Scholars Den",
        "Global Vision School", "Apex Learning Center", "Talent Grove Academy",
        "IQ Booster Institute", "Career Path Coaching", "Milestone Academy"
    ],
    "Retail": [
        "Fashion World", "Style Hub", "Trendy Threads", "The Cloth House",
        "Mega Mart", "Daily Needs Store", "ShopEasy Retail", "Value Bazaar",
        "Star Shopping Center", "City Mart", "QuickBuy Store", "FreshMart",
        "Budget Bazaar", "Premium Retail Hub", "The Shopping Lane"
    ],
    "Finance": [
        "MoneyWise Consultants", "Capital Finance", "Wealth Builders Advisory",
        "SecureInvest Financial", "TrustFund Services", "ProsperCity Finance",
        "Alpha Investments", "GoldStar Financial", "ClearPath Advisors",
        "Summit Finance Group", "Reliable Loans & Finance", "FutureWealth Planners",
        "BrightMoney Consultants", "SafeHarbor Finance", "SmartSave Advisors"
    ],
    "Real Estate": [
        "DreamHome Properties", "Urban Nest Realty", "Prime Property Group",
        "Golden Key Real Estate", "Skyline Properties", "HomeFinder Realty",
        "City Space Properties", "LandMark Realty", "NestBuilders Group",
        "HorizonHomes Realty", "TopFloor Properties", "EstateEdge Realty",
        "BuildRight Properties", "Prestige Homes", "ValueSpace Realty"
    ],
    "Automotive": [
        "AutoCare Service Center", "SpeedZone Garage", "City Motors",
        "QuickFix Auto Workshop", "DriveRight Service", "CarCare Clinic",
        "TurboTech Garage", "MotoHub Service Station", "AutoElite Workshop",
        "FastLane Auto Service", "Premier Auto Care", "WheelMaster Garage",
        "DriveWell Service Center", "AutoPoint Workshop", "MaxCare Motors"
    ],
    "Salon & Spa": [
        "GlowUp Salon", "Luxe Beauty Studio", "The Style Lounge",
        "Radiance Spa & Salon", "Urban Cuts", "PrettyPlus Beauty Parlour",
        "Bliss Spa", "Glamour Studio", "TrimTime Salon", "ChicLook Beauty",
        "Elite Hair Studio", "Serenity Spa", "Fabulous Cuts Salon",
        "The Beauty Bar", "StyleCraft Salon"
    ],
    "Electronics": [
        "TechZone Electronics", "GadgetHub", "Digital World Store",
        "SmartBuy Electronics", "PowerTech Appliances", "CircuitCity Store",
        "ElectroPro Shop", "TechMart Electronics", "DeviceHub",
        "MaxTech Store", "ByteZone Electronics", "ProGadget Shop",
        "ElectroMart", "TechPoint Store", "FutureElectronics"
    ],
    "Gym & Fitness": [
        "IronBody Gym", "FitZone Health Club", "PowerHouse Fitness",
        "FlexFit Gym", "BodyCraft Fitness Center", "StrongLife Gym",
        "PeakPerformance Fitness", "EliteFit Club", "MuscleZone Gym",
        "ActiveLife Fitness", "ProFit Gym", "HealthEdge Fitness Center",
        "MaxFit Studio", "CoreStrength Gym", "TotalFit Health Club"
    ],
}
 
STREET_NAMES = [
    "MG Road", "Gandhi Nagar", "Nehru Street", "Sector 14", "Park Avenue",
    "Civil Lines", "Model Town", "Lake View Road", "Station Road", "Main Market",
    "Commercial Street", "Brigade Road", "Anna Salai", "FC Road", "SV Road",
    "Link Road", "Ring Road", "Rajpath", "Church Street", "Mall Road"
]
 
PHONE_PREFIXES = ["98", "97", "96", "95", "94", "93", "91", "90", "88", "87"]
 
 
def generate_phone():
    prefix = random.choice(PHONE_PREFIXES)
    rest = "".join([str(random.randint(0, 9)) for _ in range(8)])
    return f"{prefix}{rest}"
 
 
def generate_address(city):
    number = random.randint(1, 999)
    street = random.choice(STREET_NAMES)
    return f"{number}, {street}, {city}"
 
 
def scrape():
    """
    NOTE: Real scraping from Justdial/Sulekha was avoided to comply with
    their Terms of Service which prohibit automated data collection.
    Mock data is used to demonstrate full-stack functionality as permitted
    by the assignment guidelines.
    
    Data represents realistic Indian business listings across 10 cities,
    10 categories, and 4 sources — totaling 500+ records.
    """
    listings = []
    categories = list(CATEGORIES.keys())

    for category, business_names in CATEGORIES.items():
        for city in CITIES:
            source = random.choice(SOURCES)
            # 5-6 listings per city per category
            count = random.randint(5, 6)
            for _ in range(count):
                name = random.choice(business_names)
                suffix = random.choice(["", " Pvt Ltd", " & Co", " Services", " Group", ""])
                listings.append({
                    "business_name": name + suffix,
                    "category": category,
                    "city": city,
                    "address": generate_address(city),
                    "phone_number": generate_phone(),
                    "source": source,
                })
 
    random.shuffle(listings)
 
    print(f"✅ Total mock listings generated: {len(listings)}")
    return listings
 
 
if __name__ == "__main__":
    data = scrape()
    print(f"Sample listing: {data[0]}")
    print(f"Sample listing: {data[1]}")
    print(f"Sample listing: {data[2]}")