import requests
import os
import json
import pygame
import time


THIS_FOLDER = os.path.dirname(os.path.realpath(__file__))
filename = "camp_4_availability.json"



def get_availability():
    print('Getting Availability...')

    cookies = {
        'cwr_u': '92e04855-04ac-4d81-953c-1b2ffbc0e7c5',
        '_gcl_gs': '2.1.k1$i1747200356$u18525114',
        '_ga': 'GA1.1.1377944828.1747200357',
        '_gcl_au': '1.1.2073199493.1747200357.1503222467.1747200371.1747200371',
        'r1s-fingerprint': 'l5OuGN7q8hcvN+yOrJbyTSA4W7sDjBNa6bDxiGOLoKaA8K3mNRpdNaltb0uHfFhMma3gMkthdVHXouzXsDyXDw==',
        '_hjSessionUser_2219619': 'eyJpZCI6ImM0YTY5NGRhLTA4MmUtNTFmOC05ODdiLTczZGFjOTU3YmY2MyIsImNyZWF0ZWQiOjE3NDcyMDAzNTc1ODgsImV4aXN0aW5nIjp0cnVlfQ==',
        '_hjSession_2219619': 'eyJpZCI6Ijk5MGI5NTQ3LTA4Y2QtNDY0My1hMTdmLWJiYjY0OTA0NGVmOSIsImMiOjE3NDcyMzI2MDM2MzgsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowLCJzcCI6MH0=',
        '_gcl_aw': 'GCL.1747234791.Cj0KCQjwoNzABhDbARIsALfY8VPJePRrkI5IohtPh3rG1j95xlcedSKYdeL5m0x3HBQGep7F0Mh0JaUaAkcmEALw_wcB',
        '_ga_9TNNMGP8WJ': 'GS2.1.s1747232602$o2$g1$t1747234859$j0$l0$h0',
        'kampyleUserSession': '1747234860138',
        'kampyleUserSessionsCount': '281',
        'kampyleSessionPageCounter': '1',
        'kampyleUserPercentile': '95.56376018955474',
        'cwr_s': 'eyJzZXNzaW9uSWQiOiJiYzhjNTk1Mi1mYzVmLTRiNDEtOTcyNS02MjkxMzJjM2RkMTMiLCJyZWNvcmQiOnRydWUsImV2ZW50Q291bnQiOjE4NjIsInBhZ2UiOnsicGFnZUlkIjoiL2NhbXBpbmcvY2FtcGdyb3VuZHMvMTAwMDQxNTIiLCJpbnRlcmFjdGlvbiI6MCwicmVmZXJyZXIiOiIiLCJyZWZlcnJlckRvbWFpbiI6IiIsInN0YXJ0IjoxNzQ3MjAwMzU3MDQ4fX0=',
        '_ga_X10C0SX7L7': 'GS2.1.s1747232602$o2$g1$t1747234933$j55$l1$h1940259352$d8TIVYOONZiGIAkdGLiwNXbQYluMyzFt3nw',
    }

    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'en-US,en;q=0.9,fr;q=0.8,es;q=0.7',
        'priority': 'u=1, i',
        'referer': 'https://www.recreation.gov/camping/campgrounds/10004152?gad_source=1&gad_campaignid=14253682004&gbraid=0AAAAACzIa84GwYl_7sxU9MK6X-WsWkL7K&gclid=Cj0KCQjwoNzABhDbARIsALfY8VPJePRrkI5IohtPh3rG1j95xlcedSKYdeL5m0x3HBQGep7F0Mh0JaUaAkcmEALw_wcB&tab=campsites',
        'sec-ch-ua': '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"macOS"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
        # 'cookie': 'cwr_u=92e04855-04ac-4d81-953c-1b2ffbc0e7c5; _gcl_gs=2.1.k1$i1747200356$u18525114; _ga=GA1.1.1377944828.1747200357; _gcl_au=1.1.2073199493.1747200357.1503222467.1747200371.1747200371; r1s-fingerprint=l5OuGN7q8hcvN+yOrJbyTSA4W7sDjBNa6bDxiGOLoKaA8K3mNRpdNaltb0uHfFhMma3gMkthdVHXouzXsDyXDw==; _hjSessionUser_2219619=eyJpZCI6ImM0YTY5NGRhLTA4MmUtNTFmOC05ODdiLTczZGFjOTU3YmY2MyIsImNyZWF0ZWQiOjE3NDcyMDAzNTc1ODgsImV4aXN0aW5nIjp0cnVlfQ==; _hjSession_2219619=eyJpZCI6Ijk5MGI5NTQ3LTA4Y2QtNDY0My1hMTdmLWJiYjY0OTA0NGVmOSIsImMiOjE3NDcyMzI2MDM2MzgsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowLCJzcCI6MH0=; _gcl_aw=GCL.1747234791.Cj0KCQjwoNzABhDbARIsALfY8VPJePRrkI5IohtPh3rG1j95xlcedSKYdeL5m0x3HBQGep7F0Mh0JaUaAkcmEALw_wcB; _ga_9TNNMGP8WJ=GS2.1.s1747232602$o2$g1$t1747234859$j0$l0$h0; kampyleUserSession=1747234860138; kampyleUserSessionsCount=281; kampyleSessionPageCounter=1; kampyleUserPercentile=95.56376018955474; cwr_s=eyJzZXNzaW9uSWQiOiJiYzhjNTk1Mi1mYzVmLTRiNDEtOTcyNS02MjkxMzJjM2RkMTMiLCJyZWNvcmQiOnRydWUsImV2ZW50Q291bnQiOjE4NjIsInBhZ2UiOnsicGFnZUlkIjoiL2NhbXBpbmcvY2FtcGdyb3VuZHMvMTAwMDQxNTIiLCJpbnRlcmFjdGlvbiI6MCwicmVmZXJyZXIiOiIiLCJyZWZlcnJlckRvbWFpbiI6IiIsInN0YXJ0IjoxNzQ3MjAwMzU3MDQ4fX0=; _ga_X10C0SX7L7=GS2.1.s1747232602$o2$g1$t1747234933$j55$l1$h1940259352$d8TIVYOONZiGIAkdGLiwNXbQYluMyzFt3nw',
    }

    params = {
        'start_date': '2025-07-01T00:00:00.000Z',
    }

    response = requests.get(
        'https://www.recreation.gov/api/camps/availability/campground/10004152/month',
        params=params,
        cookies=cookies,
        headers=headers,
    )

    data = response.json()
    with open(f'{THIS_FOLDER}/{filename}', 'w') as f:
        json.dump(data, f, indent=2)

    return data

def process_data(_data:dict):
    dates_to_check = [
        "2025-07-16T00:00:00Z",
        "2025-07-17T00:00:00Z",
        "2025-07-18T00:00:00Z"
    ]

    data = _data["campsites"]["10046502"]["availabilities"]

    for date in dates_to_check:
        status = data[date]
        print(f' {date} - {status}')
        if status not in ["Reserved", "Not Reservable", "NYR"]:
            alarm()

def alarm():
    file = f"{THIS_FOLDER}/alarm.mp3"
    try:
        pygame.mixer.init()
        pygame.mixer.music.load(file)
        pygame.mixer.music.play()

    # Wait for the music to finish
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
    except Exception as e:
        print(f"Error playing MP3: {e}")

def main():

    i = 1
    interval = 5

    while True:
        print(f'Iteration {i}')
        data = get_availability()

        # with open(f'{THIS_FOLDER}/{filename}', 'r') as f:
        # data = json.load(f)
        process_data(data)

        print(f'\nSleeping for {interval} seconds...\n')
        time.sleep(interval)

        i+=1


if __name__ == '__main__':
    main()