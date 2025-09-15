from newsapi import NewsApiClient
import ezgmail
import os

# Read API key from environment variable
api_key = os.getenv('NEWS_API_KEY')

if not api_key:
    raise EnvironmentError('NEWS_API_KEY environment variable not set.')
newsapi = NewsApiClient(api_key=api_key)

# Supply necessary information here
search_term = ''
email = ''
subject = ''

# Collect news info into a string
news_info = ""
data = newsapi.get_everything(q=search_term)

for article in data['articles']:
    title = article.get('title')
    description = article.get('description')
    url = article.get('url')
    content = article.get('content')
    news_info += f"Title: {title}\nDescription: {description}\nURL: {url}\n\n"

# Initialize ezgmail (make sure credentials.json is present)
cred_path = os.path.join(os.path.dirname(__file__), 'credentials.json')
if not os.path.exists(cred_path):
    raise FileNotFoundError('credentials.json not found in script directory.')
ezgmail.init(tokenFile='token.json', credentialsFile='credentials.json')

# Send the news info as an email
ezgmail.send(email, subject, news_info)