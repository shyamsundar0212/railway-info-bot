"""
Railway knowledge base containing structured information about
ticket types, boarding rules, platform usage, and station facilities.

This serves as the retrieval context for the explainer bot.
"""

RAILWAY_KNOWLEDGE = {
    "ticket_types": """
## Railway Ticket Types

### 1. General (Unreserved) Ticket
- Available for immediate travel without prior reservation.
- No seat or berth is guaranteed; passengers travel on a first-come, first-served basis.
- Valid for short-distance and suburban travel.
- Can be purchased from station counters or UTS (Unreserved Ticketing System) mobile app.
- Typically the most affordable ticket category.

### 2. Reserved Ticket
- Guarantees a confirmed seat or berth on a specific train.
- Must be booked in advance through counters, IRCTC website, or authorized agents.
- Includes classes such as Sleeper (SL), AC 3-Tier (3A), AC 2-Tier (2A), AC First Class (1A), and AC Chair Car (CC).
- Passengers receive a PNR (Passenger Name Record) number upon booking.

### 3. Waitlisted (WL) Ticket
- Issued when all confirmed seats are booked; the passenger is placed on a waiting list.
- Confirmation depends on cancellations by other passengers.
- If the ticket is not confirmed before chart preparation, it is automatically cancelled and a refund is initiated.
- WL tickets do not permit boarding unless confirmed.

### 4. RAC (Reservation Against Cancellation) Ticket
- A partially confirmed ticket where two passengers share one berth (side-lower in sleeper coaches).
- RAC passengers are allowed to board the train.
- RAC tickets may get fully confirmed if other passengers cancel.

### 5. Tatkal Ticket
- A premium-priced ticket available for last-minute travel.
- Booking opens one day before the journey date (at 10:00 AM for AC classes and 11:00 AM for non-AC classes).
- Limited quota available; fills up quickly.
- Higher cancellation charges apply.
- No refund on cancellation after chart preparation.

### 6. Premium Tatkal Ticket
- Similar to Tatkal but with dynamic pricing — fare increases with demand.
- No cancellation or refund is permitted under any circumstances.
- Booking opens at the same time as Tatkal.

### 7. Platform Ticket
- Allows a non-traveller to enter the platform area of a railway station.
- Does NOT permit travel on any train.
- Valid only for a limited duration (typically 2 hours).
- Priced nominally (usually ₹10–₹50 depending on the station).

### 8. Season Ticket (Monthly/Quarterly Pass)
- Designed for regular commuters (daily travellers).
- Available as monthly or quarterly passes.
- Valid only for a specific route and class (First Class or Second Class in suburban systems).
- Significant cost savings compared to buying daily tickets.

### 9. Circular Journey Ticket
- Allows travel on a predefined circular route, returning to the originating station.
- Must be used within the validity period.
- Available for specific routes announced by railway zones.

### 10. Foreign Tourist Quota (FTQ) Ticket
- Reserved quota for foreign nationals and NRIs.
- Must be booked in person at select reservation counters with valid passport and visa.
- Available for popular long-distance routes.

### 11. Concessional Ticket
- Discounted tickets available for eligible categories: senior citizens, students, persons with disabilities, press correspondents, war widows, and others.
- Requires valid proof of eligibility at the time of booking and travel.
- Concession percentage varies by category and class of travel.
""",

    "boarding_rules": """
## Boarding Rules at Railway Stations

### Before Boarding
- Passengers must carry a valid ticket (printed or digital) along with a government-issued photo ID (Aadhaar, Passport, Voter ID, Driving License, etc.).
- Arrive at the station at least 15–30 minutes before the scheduled departure.
- Check the reservation chart displayed on the platform or on the coach for your coach number and seat/berth number.
- Verify the train number, train name, and destination on the display boards.

### Boarding Process
1. Locate your platform number from the station display boards, announcement system, or inquiry counters.
2. Proceed to the correct platform through the foot overbridge (FOB) or subway.
3. Stand behind the yellow safety line on the platform while waiting for the train.
4. Identify your coach by matching the coach position indicator on the platform with your ticket.
5. Board the train only after it has come to a complete stop.
6. Show your ticket to the TTE (Travelling Ticket Examiner) when requested during the journey.

### Luggage Rules
- Each passenger is entitled to carry a limited amount of free luggage depending on the class of travel:
  - First Class / AC First: 70 kg
  - AC 2-Tier / AC 3-Tier / AC Chair Car: 40 kg
  - Sleeper Class: 40 kg
  - Second Class (Unreserved): 35 kg
- Luggage exceeding the free allowance is subject to excess luggage charges.
- Dangerous goods (explosives, flammable liquids, compressed gases) are strictly prohibited.

### Important Boarding Rules
- Unreserved passengers should board only general (unreserved) coaches.
- Reserved passengers must board their assigned coach only.
- Boarding or alighting from a moving train is a punishable offence under the Railways Act.
- Chain pulling without valid reason is a criminal offence, punishable with fine and imprisonment.
- Travelling without a valid ticket (ticketless travel) attracts a penalty fine.
- Smoking is prohibited on trains and at railway stations.
- E-catering orders can be placed for delivery at specific stations during the journey.

### For Senior Citizens and Persons with Disabilities
- Lower berths are preferentially allotted to senior citizens (60+ male, 58+ female) and persons with disabilities.
- Wheelchair assistance is available at major stations upon request.
- Divyangjan (persons with disabilities) coaches are available on select trains.
""",

    "platform_usage": """
## Platform Numbering and Usage

### Platform Numbering
- Platforms at railway stations are numbered sequentially, typically starting from Platform 1.
- Platform 1 is usually the main platform closest to the station building and booking offices.
- Higher-numbered platforms are located farther from the main entrance.
- Some stations have sub-platforms (e.g., Platform 1A, 1B) for handling additional trains.

### How to Find Your Platform
- Check the electronic display boards at the station entrance and inside the concourse area.
- Listen for platform announcements over the Public Address (PA) system.
- Use the NTES (National Train Enquiry System) app or website for platform information.
- Visit the station inquiry counter if uncertain.
- Platform assignments can change; always verify close to departure time.

### Platform Layout and Facilities
- Each platform has a yellow safety line — passengers must stand behind this line when a train is arriving or passing through.
- Coach position indicators (A1, A2, B1, B2, etc.) are displayed along the platform to help passengers identify where their coach will stop.
- Waiting halls and seating are available on most platforms.
- Drinking water (RO filtered) taps are available on platforms at major stations.
- Platform shelters and shaded areas protect passengers from sun and rain.

### Foot Overbridges (FOBs) and Subways
- FOBs connect platforms over the railway tracks; escalators and lifts are available at major stations.
- Subways provide underground passage between platforms at some stations.
- Always use FOBs or subways to cross tracks — crossing tracks on foot is illegal and extremely dangerous.

### Platform Dos and Don'ts
- **Do** keep the platform clean; use dustbins provided.
- **Do** stand behind the yellow line while trains pass.
- **Do** use the FOB or subway to change platforms.
- **Don't** sit on the platform edge or near the tracks.
- **Don't** cross railway tracks on foot.
- **Don't** litter on platforms or tracks.
- **Don't** engage with unauthorized vendors or touts.
""",

    "station_facilities": """
## Railway Station Facilities

### Ticketing Facilities
- Booking counters for reserved and unreserved tickets.
- Automatic Ticket Vending Machines (ATVMs) for quick unreserved ticket purchase.
- UTS mobile app for unreserved ticket booking.
- Current reservation counters for same-day travel.
- Tatkal counters open at designated timings.

### Passenger Amenities
- **Waiting Rooms**: Available for reserved ticket holders; separate for AC and non-AC passengers at major stations.
- **Retiring Rooms**: Bookable rooms for short stays at the station, available at select stations.
- **Cloak Rooms**: Secure luggage storage facility where passengers can deposit bags for a fee.
- **Restrooms/Toilets**: Available on all platforms; Pay-and-Use toilets maintained at major stations.
- **Drinking Water**: RO-purified drinking water available at platforms and waiting areas.
- **Wi-Fi**: Free Wi-Fi available at over 6,000 stations through RailTel.

### Food and Refreshment
- IRCTC-authorized food stalls and catering services on platforms.
- Jan Aahaar canteens offering meals at subsidized rates at select stations.
- Vending machines for beverages and snacks.
- Food courts and restaurants at major stations.
- E-catering service allows ordering food to your seat during the journey.

### Safety and Security
- Railway Protection Force (RPF) posts at all stations.
- CCTV surveillance across platforms and station premises.
- Emergency help: Dial 139 (Rail Madad) for any assistance or complaints.
- Women-only waiting areas at select stations.
- Lost and found counters for retrieving misplaced belongings.

### Accessibility
- Ramps and tactile paths for visually impaired passengers.
- Escalators and elevators at major stations.
- Wheelchair availability at A1 and A-category stations on request.
- Divyangjan-friendly toilets at redeveloped stations.
- Battery-operated vehicles for intra-station transport at large stations.

### Commercial Services
- ATMs and bank branches at major stations.
- Prepaid taxi and auto-rickshaw counters outside station exits.
- Book stalls, magazine shops, and convenience stores.
- Mobile charging stations at select platforms.
- Parcel and courier booking offices.

### Digital Amenities
- Real-time train information displays on digital boards.
- Public Address (PA) system for train arrival/departure announcements.
- QR-code-based information at station premises.
- Rail Madad app for complaints, feedback, and assistance.
- IRCTC iMudra digital wallet accepted at station facilities.

### Medical Facilities
- First-aid rooms available at major stations.
- Medical booths or health kiosks at A1-category stations.
- Emergency medical response through station managers.
""",

    "railway_rules": """
## Summary of Key Railway Rules for Passengers

### Ticketing Rules
- Every passenger must possess a valid ticket before boarding a train.
- Ticketless travel is a punishable offence under Section 137 of the Railways Act, 1989.
- Passengers caught without a valid ticket must pay the fare plus a penalty.
- Tickets are non-transferable; the name on the ticket must match the traveller's ID.
- E-tickets must be accompanied by a valid photo ID during travel.

### Conduct Rules
- Smoking, consumption of alcohol, and use of drugs is prohibited on trains and at stations.
- Passengers must not deface or damage railway property.
- Unauthorized chain pulling attracts a fine of up to ₹1,000 or imprisonment.
- Obscene or violent behavior towards co-passengers or railway staff is punishable.
- Travelling on the footboard or rooftop of trains is illegal and life-threatening.

### Reservation Rules
- Reservation charts are prepared approximately 4 hours before departure.
- After chart preparation, unreserved WL tickets are automatically cancelled.
- RAC passengers are entitled to board and share a berth.
- Passengers must occupy only the seat/berth allotted to them on the chart.
- Upgrading to a higher class without authorization is not permitted.

### Refund and Cancellation Rules
- Confirmed tickets can be cancelled for a partial refund, subject to cancellation charges.
- Refund percentage decreases as the departure time approaches.
- No refund is available after chart preparation for waitlisted tickets (auto-cancelled).
- Tatkal tickets have higher cancellation charges; Premium Tatkal tickets have no refund.
- TDR (Ticket Deposit Receipt) can be filed for late-running trains, AC failure, or non-accommodation.

### Safety Rules
- Do not cross railway tracks; always use the foot overbridge or subway.
- Stand behind the yellow line on the platform.
- Do not board or alight from a moving train.
- Report unattended luggage or suspicious items to RPF immediately.
- In case of emergency, use the emergency exit or contact the Guard of the train.

### Complaint and Grievance
- Passengers can file complaints via Rail Madad (app, website, or helpline 139).
- Complaints regarding cleanliness, food quality, staff behavior, and security can be registered.
- IRCTC handles complaints related to e-ticket bookings and e-catering.
- Consumer forum complaints can be filed for unresolved grievances.
""",

    "general_info": """
## General Railway Information

### Indian Railways Overview
- Indian Railways is one of the largest railway networks in the world.
- It operates over 13,000 passenger trains daily, connecting more than 7,000 stations.
- Managed by the Ministry of Railways, Government of India.
- Divided into 17 railway zones, each headed by a General Manager.

### Classes of Travel
- **1A (AC First Class)**: Most premium class with private cabins, individual berths, and personalized service.
- **2A (AC 2-Tier)**: Air-conditioned sleeper with curtains for privacy, 2 tiers of berths.
- **3A (AC 3-Tier)**: Air-conditioned sleeper with 3 tiers of berths, no curtains.
- **3E (AC 3-Tier Economy)**: Similar to 3A but in LHB coaches with slightly more berths per coach.
- **CC (AC Chair Car)**: Air-conditioned seating class for day travel.
- **EC (Executive Chair Car)**: Premium AC seating with wider seats and better amenities.
- **SL (Sleeper Class)**: Non-AC sleeper with 3 tiers of berths, open windows with grills.
- **2S (Second Sitting)**: Non-AC seating class for short-distance day travel.
- **GN (General/Unreserved)**: No reserved seats, first-come-first-served.

### Types of Trains
- **Vande Bharat Express**: Semi-high-speed, fully AC chair car trains with modern amenities.
- **Rajdhani Express**: Fully AC trains connecting state capitals to New Delhi.
- **Shatabdi Express**: Fully AC day-travel trains for intercity routes.
- **Duronto Express**: Non-stop long-distance AC/non-AC trains.
- **Garib Rath**: Affordable AC train service for budget-conscious passengers.
- **Humsafar Express**: Fully AC 3-Tier trains with enhanced amenities.
- **Superfast Express**: Trains with an average speed above 55 km/h, with a superfast surcharge.
- **Express / Mail Trains**: Regular long-distance trains stopping at major stations.
- **Passenger / MEMU / DEMU Trains**: Slow trains stopping at all stations on the route.
- **Suburban / Local Trains**: Short-distance commuter trains in metropolitan areas (Mumbai, Chennai, Kolkata, Hyderabad).

### Key Digital Services
- **IRCTC (irctc.co.in)**: Official platform for ticket booking, e-catering, and tourism packages.
- **NTES**: National Train Enquiry System for real-time train running status.
- **UTS App**: Mobile app for unreserved suburban ticket booking.
- **Rail Madad**: Complaint and assistance platform (helpline: 139).
- **RailTel Wi-Fi**: Free Wi-Fi at thousands of stations.
"""
}


def get_all_context():
    """Return all knowledge base content as a single context string."""
    return "\n\n---\n\n".join(RAILWAY_KNOWLEDGE.values())


def retrieve_relevant_chunks(query: str) -> str:
    """
    Simple keyword-based retrieval to find relevant knowledge chunks.
    Returns the most relevant sections based on keyword matching.
    """
    query_lower = query.lower()

    keyword_map = {
        "ticket_types": [
            "ticket", "type", "category", "unreserved", "reserved", "waitlist",
            "rac", "tatkal", "premium", "season", "pass", "platform ticket",
            "concession", "tourist", "general ticket", "booking class",
            "first class", "sleeper", "ac", "chair car",
        ],
        "boarding_rules": [
            "board", "boarding", "rule", "luggage", "baggage", "id",
            "identity", "proof", "tte", "examiner", "chain pull",
            "senior citizen", "wheelchair", "disabled", "divyangjan",
            "enter train", "get on", "alight",
        ],
        "platform_usage": [
            "platform", "number", "overbridge", "subway", "fob",
            "yellow line", "coach position", "indicator", "track",
            "cross", "display board", "announcement",
        ],
        "station_facilities": [
            "facility", "facilities", "station", "waiting room",
            "cloak room", "retiring room", "toilet", "restroom",
            "water", "wifi", "wi-fi", "food", "canteen", "catering",
            "atm", "taxi", "medical", "first aid", "lost", "found",
            "security", "rpf", "cctv", "ramp", "escalator", "lift",
            "charging",
        ],
        "railway_rules": [
            "rule", "law", "offence", "fine", "penalty", "refund",
            "cancel", "cancellation", "tdr", "complaint", "grievance",
            "smoking", "alcohol", "misconduct", "act", "punish",
            "rail madad",
        ],
        "general_info": [
            "class", "classes", "travel class", "rajdhani", "shatabdi",
            "vande bharat", "duronto", "express", "train type",
            "types of train", "irctc", "ntes", "uts", "suburban",
            "local train", "zone", "overview", "indian railways",
            "garib rath", "humsafar",
        ],
    }

    scores = {}
    for section, keywords in keyword_map.items():
        score = sum(1 for kw in keywords if kw in query_lower)
        if score > 0:
            scores[section] = score

    if not scores:
        return get_all_context()

    sorted_sections = sorted(scores, key=scores.get, reverse=True)
    top_sections = sorted_sections[:3]

    chunks = [RAILWAY_KNOWLEDGE[section] for section in top_sections]
    return "\n\n---\n\n".join(chunks)
