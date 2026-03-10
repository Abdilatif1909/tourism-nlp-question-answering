import random
import csv

cities = [
    ('Samarkand', 'Registan Square, Shah-i-Zinda and Bibi-Khanym Mosque'),
    ('Bukhara', 'Ark Fortress, Poi-Kalyan complex and Lyabi-Hauz'),
    ('Khiva', 'Itchan Kala, Kalta Minor Minaret and Kuhna Ark'),
    ('Tashkent', 'Khast Imam complex, Amir Temur Square and Chorsu Bazaar'),
    ('Shahrisabz', 'Ak-Saray Palace ruins and Dorut-Tilavat complex'),
    ('Nukus', 'Savitsky Museum and Karakalpakstan State Art Museum'),
    ('Termez', 'Buddhist ruins at Fayaz Tepe and Sultan Saodat Mausoleum')
]

categories = ['Historical', 'Cultural', 'Religious', 'Architecture', 'Museum', 'Activities']

# Question templates
q_templates = [
    "What places should I visit in {city}?",
    "What are the must-see attractions in {city}?",
    "Where can I find {category} sites in {city}?",
    "Can you recommend some {category} spots in {city}?",
    "What famous {category} landmarks are in {city}?",
    "Which {category} monuments are worth seeing in {city}?",
    "What {category} museums are there in {city}?",
    "What {category} activities can tourists do in {city}?",
    "Which {category} religious sites are located in {city}?",
    "What is interesting to see in {city} for {category}?",
    "Tell me about {category} places in {city}.",
    "What {category} experiences are available in {city}?",
    "Where should I go for {category} in {city}?",
    "What are the top {category} attractions in {city}?",
    "Can you suggest {category} tours in {city}?"
]

# Answer templates (1-2 sentences)
answer_templates = [
    "You can visit {attraction} which are among the most famous {category} landmarks in {city}.",
    "The {attraction} in {city} offer a great insight into {category} heritage.",
    "{city} is known for {attraction}, perfect for {category} enthusiasts.",
    "Visitors to {city} often explore {attraction} to experience {category} culture.",
    "Don't miss {attraction} in {city}, a highlight of {category} tourism.",
    "The {attraction} provide an excellent opportunity to learn about {category} in {city}.",
    "In {city}, {attraction} are key {category} sites that attract many tourists.",
    "Explore {attraction} in {city} for a deep dive into {category} history.",
    "The {attraction} in {city} showcase remarkable {category} architecture and culture.",
    "Tourists love visiting {attraction} in {city} for its {category} significance."
]

rows = []
for i in range(1000):
    city, attraction = random.choice(cities)
    category = random.choice(categories)
    tmpl = random.choice(q_templates)
    question = tmpl.format(city=city, category=category.lower())
    ans_tmpl = random.choice(answer_templates)
    answer = ans_tmpl.format(city=city, attraction=attraction, category=category.lower())
    rows.append({'question': question, 'answer': answer, 'location': city, 'category': category})

# Write to CSV
with open('data/tourism_dataset.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['question','answer','location','category'])
    writer.writeheader()
    writer.writerows(rows)

print(f'Generated {len(rows)} entries')