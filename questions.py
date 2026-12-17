import random

# split the questions into three difficulty levels
QUESTIONS = {
    'easy': {
        'France': 'Paris',
        'Italy': 'Rome',
        'Germany': 'Berlin',
        'Spain': 'Madrid',
        'Japan': 'Tokyo',
        'United Kingdom': 'London',
        'Egypt': 'Cairo',
        'Greece': 'Athens',
        'Portugal': 'Lisbon',
        'Ireland': 'Dublin',
    },
    'medium': {
        'Canada': 'Ottawa',
        'Australia': 'Canberra',
        'Brazil': 'Brasilia',
        'Turkey': 'Ankara',
        'Poland': 'Warsaw',
        'Norway': 'Oslo',
        'Finland': 'Helsinki',
        'Argentina': 'Buenos Aires',
        'Kenya': 'Nairobi',
        'New Zealand': 'Wellington',
    },
    'hard': {
        'Mongolia': 'Ulaanbaatar',
        'Bhutan': 'Thimphu',
        'Kyrgyzstan': 'Bishkek',
        'Tajikistan': 'Dushanbe',
        'Madagascar': 'Antananarivo',
        'Belize': 'Belmopan',
        'Suriname': 'Paramaribo',
        'Botswana': 'Gaborone',
        'Laos': 'Vientiane',
        'Brunei': 'Bandar Seri Begawan',
    },
}


def get_questions(difficulty):
    # turn the countries and capitals into a list
    questions = list(QUESTIONS[difficulty].items())

    # mix up the order so we do not ask the same question twice
    random.shuffle(questions)
    return questions
