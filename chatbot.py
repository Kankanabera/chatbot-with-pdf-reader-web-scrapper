import PyPDF2
import requests
from bs4 import BeautifulSoup

def read_pdf(file_path):
    text = ""
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def scrape_website(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    paragraphs = soup.find_all("p")
    text = " ".join(p.get_text(strip=True) for p in paragraphs)
    return text

def extract_keywords(question):
    stopwords = ["how", "to", "is", "the", "a", "an", "of", "for", "in", "on"]
    words = question.lower().split()
    keywords = [w for w in words if w not in stopwords]
    return keywords

def chatbot_response(question, pdf_text, web_text):
    keywords = extract_keywords(question)

    for line in pdf_text.split("\n"):
        for keyword in keywords:
            if keyword in line.lower():
                return "From PDF:\n" + line.strip()

    for line in web_text.split("."):
        for keyword in keywords:
            if keyword in line.lower():
                return "From Website:\n" + line.strip()

    return "Sorry, no relevant instruction found."

pdf_path = "C:\\Desktop\\AD Lab\\Lab Manual Exp 3 Chatbot.pdf"
pdf_text = read_pdf(pdf_path)
web_text = scrape_website("https://www.britannica.com/technology/unmanned-aerial-vehicle")

print("Chatbot is ready. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    response = chatbot_response(user_input, pdf_text, web_text)
    print("Bot:", response, "\n")
