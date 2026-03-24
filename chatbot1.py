import os
import importlib
import requests
from bs4 import BeautifulSoup


def get_pdf_reader():
	for module_name in ("pypdf", "PyPDF2"):
		try:
			module = importlib.import_module(module_name)
			return module.PdfReader
		except ImportError:
			continue
	raise ImportError("Install either 'pypdf' or 'PyPDF2' to read PDF files.")


def read_pdf(file_path):
	text = ""
	pdf_reader_cls = get_pdf_reader()
	with open(file_path, "rb") as file:
		reader = pdf_reader_cls(file)
		for page in reader.pages:
			page_text = page.extract_text() or ""
			text += page_text + "\n"
	return text


def scrape_website(url):
	headers = {"User-Agent": "Mozilla/5.0"}
	response = requests.get(url, headers=headers, timeout=10)
	response.raise_for_status()
	soup = BeautifulSoup(response.text, "html.parser")
	paragraphs = soup.find_all("p")
	text = " ".join(p.get_text(strip=True) for p in paragraphs)
	return text


def extract_keywords(question):
	stopwords = ["how", "to", "is", "the", "a", "an", "of", "for", "in", "on"]
	words = question.lower().split()
	keywords = [word for word in words if word not in stopwords]
	return keywords


def chatbot_response(question, pdf_text, web_text):
	keywords = extract_keywords(question)

	if not keywords:
		return "Please provide a more specific question."

	for line in pdf_text.split("\n"):
		line_lower = line.lower()
		for keyword in keywords:
			if keyword in line_lower:
				return "ChatBot (From PDF):\n" + line.strip()

	for line in web_text.split("."):
		line_lower = line.lower()
		for keyword in keywords:
			if keyword in line_lower:
				return "ChatBot (From Website):\n" + line.strip()

	return "Sorry, no relevant instruction found."


def main():
	# Keep this filename in the workspace root.
	pdf_path = "lab manual exp 3 chatbot.pdf"
	if not os.path.exists(pdf_path):
		alt_name = "Lab Manual Exp 3 Chatbot.pdf"
		if os.path.exists(alt_name):
			pdf_path = alt_name

	if not os.path.exists(pdf_path):
		print(f"PDF file not found: {pdf_path}")
		return

	web_text = scrape_website("https://www.britannica.com/technology/unmanned-aerial-vehicle")
	pdf_text = read_pdf(pdf_path)

	print("Help Bot is ready.")
	print("Type 'exit' to quit.\n")

	while True:
		user_input = input("You: ")
		if user_input.lower() == "exit":
			print("Bot: Goodbye!")
			break

		response = chatbot_response(user_input, pdf_text, web_text)
		print("Bot:", response)


if __name__ == "__main__":
	main()