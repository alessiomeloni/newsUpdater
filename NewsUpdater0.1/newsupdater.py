import time
import json
import emoji
import telepot
import urllib3
import requests
import unidecode
from threading import Thread

class emoji:
    CheckMark = emoji.emojize(":white_check_mark:", use_aliases=True)
    ArrowRight = emoji.emojize(":arrow_right:", use_aliases=True)
    MoneyBag = emoji.emojize(":moneybag:", use_aliases=True)
    Euro = emoji.emojize(":euro:", use_aliases=True)
    Loading = emoji.emojize(":arrows_counterclockwise:", use_aliases=True)
    Error = emoji.emojize(":o:", use_aliases=True)
    Mag = emoji.emojize(":mag_right:", use_aliases=True)
    Clock = emoji.emojize(":clock7:", use_aliases=True)
    Email = emoji.emojize(":envelope_with_arrow:", use_aliases=True)
    Boom = emoji.emojize(":boom:", use_aliases=True)
    OldPrice = emoji.emojize(":x:", use_aliases=True)
    Graphic = emoji.emojize(":chart_with_downwards_trend:", use_aliases=True)
    Info = emoji.emojize(":information_source:", use_aliases=True)

#bot
bot = telepot.Bot("YOUR_TELEGRAM_BOT_TOKEN")
channels = ["@italynews24","@giornaleitaliano"]

#ansa
ansaApi = "YOUR_NEWSAPI_KEY"

def antiCrash():
    while True:
        bot.getMe()
        time.sleep(60)

def newsTitleSave(newsTitle):
    newsTitle = unidecode.unidecode(newsTitle)
    with open("news.db","a") as f:
        f.write(f"{newsTitle}\n")

def newsTitleCheck(newsTitle):
    newsTitle = unidecode.unidecode(newsTitle)
    flag = False
    with open("news.db","r") as f:
        newsDb = f.readlines()

    for news in newsDb:
        if news == newsTitle+"\n":
            flag = False
            return(flag)
        else:
            flag = True
    return(flag)

def NewsLoop():
    while True:
        i=0
        response = requests.get("https://newsapi.org/v2/top-headlines?sources=ansa&apiKey="+ansaApi)
        jsonResponse = json.loads(response.text)
        newsCount = int(jsonResponse['totalResults'])
        for i in range(i, newsCount):
            newsTitle = jsonResponse['articles'][i]['title']
            newsDesc = jsonResponse['articles'][i]['description']
            newsImage = jsonResponse['articles'][i]['urlToImage']
            newsUrl = jsonResponse['articles'][i]['url']
            if newsTitleCheck(newsTitle) == True:
                newsTitleSave(newsTitle)
                try:
                    for channel in channels:
                        bot.sendPhoto(channel, photo=f"{newsImage}", caption=f"#NEWS\n{emoji.Email} *{newsTitle}*\n\n{emoji.Info} {newsDesc}\n{emoji.ArrowRight} [Leggi l'articolo]({newsUrl})",parse_mode="Markdown")
                except Exception:
                    pass
            time.sleep(120)

print(time.strftime("[%x][%X] - News Updater Online"))
Thread(target=NewsLoop).start()
while True:
    try:
        antiCrash()
    except (urllib3.exceptions.MaxRetryError, urllib3.exceptions.ProtocolError, ConnectionResetError):
        print(time.strftime("[%x][%X] - AntiCrash: Reconnecting"))
