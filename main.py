import requests
import json
import time
import os.path

def download_jpg(url, save_path):
    headers = my_headers
    with requests.get(url, headers=headers, stream=True) as response:
        with open(save_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)

#Set headers required by scryfall
my_headers = {
    'User-Agent': 'Xmage scraper',
    'Accept': '*/*'
}

#set_request = 'sos'
#set_request = input('Input set acronym or press enter for strixhaven (sos)')

#Request data
set = requests.get(f'https://api.scryfall.com/cards/search?q=set:tmt', headers=my_headers)

#Set variable for more pages of content than the initial one returned by search
has_more = True

while has_more:
    cards = set.json()['data']
    card_data = {}
    counter = 0
    for card in cards:
        data = {}
        data['name'] = card['name']
        print(card['name'] + ' ' + card['collector_number'])
        data['image'] = card['image_uris']['large']
        data['collector_number'] = card['collector_number']
        prints = requests.get(card['prints_search_uri'], headers=my_headers)
        counter += 1
        time.sleep(0.5)
        if prints.json()['total_cards'] > 1:
            data['more_prints'] = True
        else:
            data['more_prints'] = False

        card_data[data['collector_number']] = data

    if set.json()['has_more']:
        set = requests.get(set.json()['next_page'], headers=my_headers)
    else:
        has_more = False
    counter = 0
    for entry, card in card_data.items():
        if '//' in card['name']:
            continue            
        print(counter)
        counter += 1
        image_url = card['image']
        if card['more_prints']:
            collector_number = card['collector_number']
            filename = 'images/' + card['name'] + f'.{collector_number}' + '.full.jpg'
        else:
            filename = 'images/' + card['name'] + '.full.jpg'
        download_jpg(image_url, filename)

            


#print(card_data)

