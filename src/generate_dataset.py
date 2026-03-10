import random
import csv

cities = [
    ('Samarkand','Historical'),
    ('Bukhara','Historical'),
    ('Khiva','Historical'),
    ('Tashkent','Cultural'),
    ('Shahrisabz','Architecture'),
    ('Nukus','Museum'),
    ('Termez','Religious')
]

# question templates
q_templates = [
    'What places can I visit in {city}?',
    'What are the must-see attractions in {city}?',
    'Where should I go in {city} for {type}?',
    'Can you recommend some {type} sites in {city}?',
    'What famous {type} landmarks are in {city}?',
    'Which {type} monuments are worth seeing in {city}?',
    'What {type} museums are there in {city}?',
    'What {type} activities can tourists do in {city}?',
    'Which {type} religious sites are located in {city}?',
    'What is interesting to see in {city}?'
]

answers = {
    'Samarkand': 'Registan Square, Shah-i-Zinda and Bibi-Khanym Mosque',
    'Bukhara': 'Ark Fortress, Poi-Kalyan complex and Lyabi-Hauz',
    'Khiva': 'Itchan Kala, Kalta Minor Minaret and Kuhna Ark',
    'Tashkent': 'Khast Imam complex, Amir Temur Square and Chorsu Bazaar',
    'Shahrisabz': 'Ak-Saray Palace ruins and Dorut-Tilavat complex',
    'Nukus': 'Savitsky Museum and Karakalpakstan State Art Museum',
    'Termez': 'Buddhist ruins at Fayaz Tepe and Sultan Saodat Mausoleum'
}

types = ['Historical','Cultural','Religious','Architecture','Museum']

rows = []
for i in range(200):
    city, default_cat = random.choice(cities)
    cat = random.choice(types)
    tmpl = random.choice(q_templates)
    question = tmpl.format(city=city, type=cat.lower())
    answer = answers[city]
    rows.append({'question': question, 'answer': answer, 'location': city, 'category': cat})

# write to file
with open('data/tourism_dataset.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['question','answer','location','category'])
    writer.writeheader()
    writer.writerows(rows)

print('Generated', len(rows), 'entries')
