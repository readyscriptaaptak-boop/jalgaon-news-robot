import feedparser
import psycopg2
import time

# यहाँ अपनी Supabase वाली URI डालें (पासवर्ड के साथ)
DB_URI = "postgresql://postgres:apka_password@db.xyz.supabase.co:5432/postgres"

def start_robot():
    while True:
        print("रोबोट जलगाँव की खबरें ढूँढ रहा है...")
        # Google News RSS for Jalgaon
        url = "https://news.google.com/rss/search?q=Jalgaon&hl=hi&gl=IN&ceid=IN:hi"
        feed = feedparser.parse(url)
        
        conn = psycopg2.connect(DB_URI)
        cur = conn.cursor()
        
        for entry in feed.entries:
            # खबर को सेव करना (अगर नई है तो)
            cur.execute("INSERT INTO news_robot (title, link, source) VALUES (%s, %s, %s) ON CONFLICT (link) DO NOTHING", 
                        (entry.title, entry.link, entry.source.title))
        
        conn.commit()
        cur.close()
        conn.close()
        print("डेटाबेस अपडेट हो गया। 5 मिनट का ब्रेक...")
        time.sleep(300) # हर 5 मिनट में न्यूज़ चेक करेगा

start_robot()
