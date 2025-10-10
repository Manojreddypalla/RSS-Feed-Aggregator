from flask import Flask ,redder_template,request
import feedparser
app = Flask(__name__)

RSS_FEED = {
    'yahoo': 'https://news.yahoo.com/rss/',
    'HACKERNEWS': 'https://news.ycombinator.com/rss',
    'WALLSTREET': 'https://feeds.a.dj.com/rss/RSSMarketsMain.xml,',
    'CNBC': 'https://www.cnbc.com/id/100003114/device/rss/rss.html'
}


@app.route('/')
def index():
    articles = []
    for source,feed in RSS_FEED.ITEM():
        PARSED_FEED = feedparser.parse(feed)
        entries = [(source,entry) for entry in PARSED_FEED.entries]
        articles.extend(entries)

    result = [article for article in articles if query.lower() in article[1].title.lower()]    

    return render_template(template_name_or_list:'search_results.html',articles=results,query=query)


if __name__=='__main__':
    app.run(debug=True)

