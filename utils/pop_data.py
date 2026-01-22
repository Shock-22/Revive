from core.mongo import upload_to_mongo
from pymongo import MongoClient

def populate_data():
    disasters = [
        {
            "location": "Wayanad",
            "disaster_type": "Landslide",
            "news_source": "The Hindu",
            "data": "Massive landslides triggered by heavy rainfall in Mundakkai and Chooralmala areas resulting in significant loss of life.",
            "severity": "High",
            "timestamp": "2024-07-30 02:00:00"
        },
        {
            "location": "Chennai",
            "disaster_type": "Cyclone",
            "news_source": "IMD",
            "data": "Severe Cyclonic Storm Michaung caused heavy flooding and waterlogging in Chennai.",
            "severity": "High",
            "timestamp": "2023-12-04 08:30:00"
        },
        {
            "location": "Puducherry",
            "disaster_type": "Cyclone",
            "news_source": "Times of India",
            "data": "Cyclonic storm Fengal crossed the coast causing heavy rains and strong winds.",
            "severity": "Medium",
            "timestamp": "2024-11-25 14:00:00"
        },
        {
            "location": "South Lhonak Lake",
            "disaster_type": "Flood",
            "news_source": "NDTV",
            "data": "Glacial Lake Outburst Flood (GLOF) caused flash floods in Teesta river.",
            "severity": "High",
            "timestamp": "2023-10-04 01:30:00"
        },
        {
            "location": "Joshimath",
            "disaster_type": "Land Subsidence",
            "news_source": "Indian Express",
            "data": "Land subsidence and cracks observed in hundreds of buildings.",
            "severity": "High",
            "timestamp": "2023-01-02 10:00:00"
        },
        {
            "location": "Delhi",
            "disaster_type": "Earthquake",
            "news_source": "NCS",
            "data": "Strong tremors felt in Delhi and NCR region due to a 6.4 magnitude earthquake in Nepal.",
            "severity": "Medium",
            "timestamp": "2023-11-03 23:32:00"
        },
        {
            "location": "Manali",
            "disaster_type": "Flood",
            "news_source": "ANI",
            "data": "Heavy monsoon rains caused landslides and flash floods, damaging infrastructure.",
            "severity": "Medium",
            "timestamp": "2023-07-09 12:00:00"
        },
        {
            "location": "Kutch",
            "disaster_type": "Cyclone",
            "news_source": "Times of India",
            "data": "Cyclone Biparjoy made landfall near Jakhau port with strong winds.",
            "severity": "Medium",
            "timestamp": "2023-06-15 18:30:00"
        },
        {
            "location": "Guwahati",
            "disaster_type": "Flood",
            "news_source": "Assam Tribune",
            "data": "Severe floods affected lakhs of people across multiple districts in Assam.",
            "severity": "Medium",
            "timestamp": "2024-06-20 08:00:00"
        },
        {
            "location": "Aizawl",
            "disaster_type": "Landslide",
            "news_source": "Mizoram Post",
            "data": "Landslides triggered by Cyclone Remal caused stone quarry collapse.",
            "severity": "High",
            "timestamp": "2024-05-28 06:00:00"
        },
        {
            "location": "Thoothukudi",
            "disaster_type": "Flood",
            "news_source": "The Hindu",
            "data": "Historic rainfall caused massive flooding in southern districts of Tamil Nadu.",
            "severity": "High",
            "timestamp": "2023-12-18 09:00:00"
        },
        {
            "location": "Kolkata",
            "disaster_type": "Cyclone",
            "news_source": "Telegraph",
            "data": "Cyclone Remal caused heavy rains and disruption in Kolkata and coastal areas.",
            "severity": "Medium",
            "timestamp": "2024-05-27 01:00:00"
        },
        {
            "location": "Agartala",
            "disaster_type": "Flood",
            "news_source": "PTI",
            "data": "Incessant rains caused severe flooding and landslides across Tripura.",
            "severity": "High",
            "timestamp": "2024-08-21 10:00:00"
        },
        {
            "location": "Vadodara",
            "disaster_type": "Flood",
            "news_source": "Times of India",
            "data": "Heavy rains caused Vishwamitri river to overflow, flooding Vadodara city.",
            "severity": "High",
            "timestamp": "2024-08-27 14:00:00"
        },
        {
            "location": "Vijayawada",
            "disaster_type": "Flood",
            "news_source": "The Hindu",
            "data": "Budameru rivulet overflow caused massive flooding in Vijayawada.",
            "severity": "High",
            "timestamp": "2024-09-01 11:00:00"
        },
        {
            "location": "Bhadrak",
            "disaster_type": "Cyclone",
            "news_source": "Odisha TV",
            "data": "Cyclone Dana made landfall causing heavy rain and uprooting trees.",
            "severity": "Medium",
            "timestamp": "2024-10-25 00:30:00"
        },
        {
            "location": "Delhi",
            "disaster_type": "Heatwave",
            "news_source": "IMD",
            "data": "Record-breaking temperatures recorded in Delhi, causing heat strokes.",
            "severity": "High",
            "timestamp": "2024-05-29 15:00:00"
        },
        {
            "location": "Siaha",
            "disaster_type": "Cyclone",
            "news_source": "AIR News",
            "data": "Cyclone Mocha caused damage to houses and relief camps in Mizoram.",
            "severity": "Medium",
            "timestamp": "2023-05-14 12:00:00"
        },
        {
            "location": "Nagpur",
            "disaster_type": "Flood",
            "news_source": "Lokmat",
            "data": "Flash floods due to heavy rains inundated several parts of Nagpur city.",
            "severity": "Medium",
            "timestamp": "2023-09-23 06:00:00"
        },
        {
            "location": "Patiala",
            "disaster_type": "Flood",
            "news_source": "Tribune",
            "data": "Heavy rains and breach in rivers caused flooding in Punjab districts.",
            "severity": "Medium",
            "timestamp": "2023-07-11 08:00:00"
        },
        {
            "location": "Uttarkashi",
            "disaster_type": "Tunnel Collapse",
            "news_source": "ANI",
            "data": "Silkyara tunnel collapse trapped 41 workers for 17 days.",
            "severity": "High",
            "timestamp": "2023-11-12 05:30:00"
        },
        {
            "location": "Imphal",
            "disaster_type": "Hailstorm",
            "news_source": "Sangai Express",
            "data": "Severe hailstorm caused widespread damage to houses and vehicles.",
            "severity": "Medium",
            "timestamp": "2024-05-05 14:00:00"
        },
        {
            "location": "Delhi",
            "disaster_type": "Flood",
            "news_source": "Hindustan Times",
            "data": "Yamuna river water level rose to record high, flooding low-lying areas.",
            "severity": "High",
            "timestamp": "2023-07-13 10:00:00"
        },
        {
            "location": "Raigad",
            "disaster_type": "Landslide",
            "news_source": "Times of India",
            "data": "Landslide in Irshalwadi village buried several houses.",
            "severity": "High",
            "timestamp": "2023-07-19 23:00:00"
        },
        {
            "location": "Chittagong",
            "disaster_type": "Cyclone",
            "news_source": "BBC",
            "data": "Cyclone Hamoon crossed the coast affecting nearby Indian states.",
            "severity": "Medium",
            "timestamp": "2023-10-25 02:00:00"
        },
        {
            "location": "Mumbai",
            "disaster_type": "Cyclone",
            "news_source": "IMD",
            "data": "Cyclone Tej formed in Arabian Sea, bringing rains to coastal areas.",
            "severity": "Low",
            "timestamp": "2023-10-22 10:00:00"
        },
        {
            "location": "Shillong",
            "disaster_type": "Landslide",
            "news_source": "Shillong Times",
            "data": "Incessant rains triggered landslides in multiple locations.",
            "severity": "Medium",
            "timestamp": "2024-06-18 07:00:00"
        },
        {
            "location": "Pune",
            "disaster_type": "Flood",
            "news_source": "Pune Mirror",
            "data": "Heavy rains caused waterlogging and flooding in residential areas.",
            "severity": "Medium",
            "timestamp": "2024-07-25 09:00:00"
        },
        {
            "location": "Khammam",
            "disaster_type": "Flood",
            "news_source": "Telangana Today",
            "data": "Munneru river overflowed causing floods in Khammam town.",
            "severity": "High",
            "timestamp": "2024-09-02 05:00:00"
        },
        {
            "location": "Shimla",
            "disaster_type": "Landslide",
            "news_source": "Tribune",
            "data": "Landslide at Shiv Temple in Summer Hill caused loss of lives.",
            "severity": "High",
            "timestamp": "2023-08-14 07:15:00"
        }
    ]

    # Setup Mongo connection for checking duplicates
    client = MongoClient("mongodb+srv://vishaal19:master19@cluster0.l7uzj3v.mongodb.net/?retryWrites=true&w=majority&dbname=gdsconey")
    db = client['gdsconey']
    collection = db['OcrData']

    print("Clearing existing data to ensure exactly 30 records...")
    collection.delete_many({})
    print("Collection cleared.")

    print("Starting to populate disaster data...")
    
    for disaster in disasters:
        try:
            print(f"Uploading: {disaster['disaster_type']} in {disaster['location']}")
            upload_to_mongo(disaster)
        except Exception as e:
            print(f"Error uploading {disaster['location']}: {e}")

    print("Data population completed.")

if __name__ == "__main__":
    populate_data()
